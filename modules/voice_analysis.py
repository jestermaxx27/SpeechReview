# Voice tone and pacing analysis

import librosa
import numpy as np
import os

def analyze_voice(audio_path):
    if not os.path.exists(audio_path):
        print(f"Audio file not found: {audio_path}. Check if ffmpeg is installed and working.")
        return {'duration': 0, 'tempo': 0, 'rms': 0}
    y, sr = librosa.load(audio_path)
    duration = librosa.get_duration(y=y, sr=sr)
    tempo, _ = librosa.beat.beat_track(y=y, sr=sr)
    rms = np.mean(librosa.feature.rms(y=y))
    # Placeholder for emotion/tone analysis (expand with pre-trained models)
    return {'duration': duration, 'tempo': tempo, 'rms': rms}
