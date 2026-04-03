def generate_report(face_results, voice_results, gesture_results):
    from collections import Counter
    import numpy as np

    emotion_counts = Counter(face_results)
    most_common_emotion = emotion_counts.most_common(1)[0][0] if emotion_counts else 'unknown'
    gesture_count = gesture_results.count('detected')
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

    # Analysis and suggestions
    analysis = []
    suggestions = []

    # Emotion analysis
    if most_common_emotion == 'happy':
        analysis.append("You appeared positive and approachable.")
        suggestions.append("Maintain your smile to keep the audience engaged.")
    elif most_common_emotion == 'neutral':
        analysis.append("Your facial expression was mostly neutral.")
        suggestions.append("Try to smile more to appear friendlier and more engaging.")
    else:
        analysis.append(f"Your dominant facial emotion was {most_common_emotion}.")
        suggestions.append("Consider using more positive facial expressions.")

    # Gesture analysis
    if gesture_count < 3:
        analysis.append("You used few gestures during your speech.")
        suggestions.append("Incorporate more hand and body gestures to emphasize points and appear more dynamic.")
    else:
        analysis.append("You used gestures effectively.")
        suggestions.append("Continue using gestures to support your speech.")

    # Tempo analysis
    if pacing < 80:
        analysis.append("Your speaking pace was slow.")
        suggestions.append("Try to increase your pace slightly to maintain audience interest.")
    elif pacing > 160:
        analysis.append("Your speaking pace was fast.")
        suggestions.append("Slow down a bit to ensure clarity and understanding.")
    else:
        analysis.append("Your speaking pace was well balanced.")
        suggestions.append("Maintain this pace for clear communication.")

    # RMS (energy) analysis
    if rms < 0.01:
        analysis.append("Your voice energy was low.")
        suggestions.append("Speak louder and with more energy to project confidence.")
    else:
        analysis.append("Your voice energy was good.")
        suggestions.append("Keep projecting your voice confidently.")

    report = f"""
--- Speech Analysis Report ---
Dominant Facial Emotion: {most_common_emotion}
Gestures Detected: {gesture_count} times
Voice Tempo: {pacing:.2f} BPM
Speech Duration: {duration:.2f} seconds
Voice Energy (RMS): {rms:.4f}

Analysis:
- {"\n- ".join(analysis)}

Suggestions:
- {"\n- ".join(suggestions)}
"""
    return report
