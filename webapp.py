import streamlit as st
import tempfile
from modules import video_analysis, face_emotion, voice_analysis, gesture_recognition, report_generator
import os

st.set_page_config(page_title="Speech Analyzer", layout="centered")
st.title("🎤 AI Speech Analyzer & Emotional Feedback Tool")
st.write("Upload your speech video and audio to receive emotional, tonal, and pacing feedback, plus actionable suggestions!")


video_file = st.file_uploader("Upload your speech video (mp4, avi, etc.)", type=["mp4", "avi", "mov"])

if st.button("Analyze"):
    if not video_file:
        st.error("Please upload a video file.")
    else:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp4") as temp_vid:
            temp_vid.write(video_file.read())
            video_path = temp_vid.name
        # Extract audio from video using ffmpeg via subprocess
        import subprocess
        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as temp_aud:
            audio_path = temp_aud.name
        try:
            command = [
                "ffmpeg", "-y", "-i", video_path,
                "-vn", "-acodec", "pcm_s16le", "-ar", "44100", "-ac", "2", audio_path
            ]
            subprocess.run(command, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        except subprocess.CalledProcessError as e:
            st.error(f"Audio extraction failed: {e.stderr.decode('utf-8')}. Ensure ffmpeg is installed and in your PATH.")
            os.remove(video_path)
            st.stop()
        except Exception as e:
            st.error(f"Unexpected error: {str(e)}")
            os.remove(video_path)
            st.stop()
        st.info("Analyzing... This may take a minute.")
        frames = video_analysis.extract_frames(video_path)
        face_results = face_emotion.analyze_faces(frames)
        voice_results = voice_analysis.analyze_voice(audio_path)
        gesture_results = gesture_recognition.analyze_gestures(frames)
        # Get metrics and analysis
        from modules import report_generator
        emotion_counts = {}
        if face_results:
            from collections import Counter
            emotion_counts = Counter(face_results)
            most_common_emotion = emotion_counts.most_common(1)[0][0]
        else:
            most_common_emotion = 'unknown'
        gesture_count = gesture_results.count('detected')
        import numpy as np
        pacing = voice_results.get('tempo', 0)
        duration = voice_results.get('duration', 0)
        rms = voice_results.get('rms', 0)
        # Ensure values are float, not numpy arrays
        if isinstance(pacing, np.ndarray):
            pacing = float(pacing[0]) if pacing.size > 0 else 0.0
        else:
            pacing = float(pacing)
        duration = float(duration)
        rms = float(rms)
        # Get analysis and suggestions from report_generator
        report = report_generator.generate_report(face_results, voice_results, gesture_results)
        # Parse analysis and suggestions from report
        analysis_lines = []
        suggestions_lines = []
        in_analysis = False
        in_suggestions = False
        for line in report.splitlines():
            if line.strip().startswith('Analysis:'):
                in_analysis = True
                in_suggestions = False
                continue
            if line.strip().startswith('Suggestions:'):
                in_analysis = False
                in_suggestions = True
                continue
            if in_analysis and line.strip().startswith('-'):
                analysis_lines.append(line.strip()[1:].strip())
            if in_suggestions and line.strip().startswith('-'):
                suggestions_lines.append(line.strip()[1:].strip())
        st.success("Analysis Complete!")
        # Display metrics in columns
        st.markdown("### Key Metrics")
        col1, col2, col3 = st.columns(3)
        col1.metric("Dominant Emotion", most_common_emotion)
        col2.metric("Gestures Detected", gesture_count)
        col3.metric("Tempo (BPM)", f"{pacing:.2f}")
        st.markdown(f"**Speech Duration:** {duration:.2f} seconds  ")
        st.markdown(f"**Voice Energy (RMS):** {rms:.4f}")
        # Display analysis and suggestions as bullet lists
        st.markdown("### Analysis")
        st.markdown("\n".join([f"- {a}" for a in analysis_lines]))
        st.markdown("### Suggestions")
        st.markdown("\n".join([f"- {s}" for s in suggestions_lines]))
        os.remove(video_path)
        os.remove(audio_path)
