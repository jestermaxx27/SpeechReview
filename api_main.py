from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import tempfile
import os
import subprocess
import modules.video_analysis as video_analysis
import modules.face_emotion as face_emotion
import modules.voice_analysis as voice_analysis
import modules.gesture_recognition as gesture_recognition
from modules import report_generator
import numpy as np

app = FastAPI()

# Allow CORS for local React dev
app.add_middleware(
	CORSMiddleware,
	allow_origins=["*"],
	allow_credentials=True,
	allow_methods=["*"],
	allow_headers=["*"],
)

@app.post("/analyze")
async def analyze_video(file: UploadFile = File(...)):
	# Save uploaded video to temp file
	with tempfile.NamedTemporaryFile(delete=False, suffix=".mp4") as temp_vid:
		temp_vid.write(await file.read())
		video_path = temp_vid.name
	# Extract audio using ffmpeg
	with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as temp_aud:
		audio_path = temp_aud.name
	try:
		command = [
			"ffmpeg", "-y", "-i", video_path,
			"-vn", "-acodec", "pcm_s16le", "-ar", "44100", "-ac", "2", audio_path
		]
		result = subprocess.run(command, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
		print("FFmpeg output:", result.stdout.decode('utf-8'))
	except subprocess.CalledProcessError as e:
		print("FFmpeg error output:", e.stderr.decode('utf-8'))
		os.remove(video_path)
		os.remove(audio_path)
		return JSONResponse(status_code=500, content={
			"error": f"Audio extraction failed: {e.stderr.decode('utf-8')}"
		})
	except Exception as e:
		os.remove(video_path)
		os.remove(audio_path)
		return JSONResponse(status_code=500, content={
			"error": f"Unexpected error: {str(e)}"
		})
	# Run analysis
	frames = video_analysis.extract_frames(video_path)
	face_results = face_emotion.analyze_faces(frames)
	voice_results = voice_analysis.analyze_voice(audio_path)
	gesture_results = gesture_recognition.analyze_gestures(frames)
	# Metrics
	from collections import Counter
	if face_results:
		emotion_counts = Counter(face_results)
		most_common_emotion = emotion_counts.most_common(1)[0][0]
		all_emotions = dict(emotion_counts)
	else:
		most_common_emotion = 'unknown'
		all_emotions = {}
	gesture_count = gesture_results.count('detected')
	pacing = voice_results.get('tempo', 0)
	duration = voice_results.get('duration', 0)
	rms = voice_results.get('rms', 0)
	if isinstance(pacing, np.ndarray):
		pacing = float(pacing[0]) if pacing.size > 0 else 0.0
	else:
		pacing = float(pacing)
	duration = float(duration)
	rms = float(rms)
	# Report
	report = report_generator.generate_report(face_results, voice_results, gesture_results)
	# Parse analysis and suggestions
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
	# Clean up temp files
	os.remove(video_path)
	os.remove(audio_path)
	# Return results as JSON
	return {
		"dominant_emotion": most_common_emotion,
		"emotions": all_emotions,  # New: all detected emotions and their counts
		"gestures_detected": gesture_count,
		"tempo_bpm": round(pacing, 2),
		"duration_sec": round(duration, 2),
		"voice_rms": round(rms, 4),
		"analysis": analysis_lines,
		"suggestions": suggestions_lines
	}
