# Entry point for the Speech Analyzer tool
# Usage: python main.py <video_file>

from modules import video_analysis, face_emotion, voice_analysis, gesture_recognition, report_generator
import sys

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python main.py <video_file> <audio_file>")
        sys.exit(1)
    video_file = sys.argv[1]
    audio_file = sys.argv[2]
    print("Analyzing video and audio...\n")
    frames = video_analysis.extract_frames(video_file)
    face_results = face_emotion.analyze_faces(frames)
    voice_results = voice_analysis.analyze_voice(audio_file)
    gesture_results = gesture_recognition.analyze_gestures(frames)
    report = report_generator.generate_report(face_results, voice_results, gesture_results)
    print(report)
