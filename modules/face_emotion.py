# Facial emotion analysis using OpenCV (smile detection as happiness proxy)
import cv2

def analyze_faces(frames):
    emotions = []
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    smile_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_smile.xml')
    eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')
    for frame in frames:
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)
        emotion = 'neutral'
        for (x, y, w, h) in faces:
            roi_gray = gray[y:y+h, x:x+w]
            smiles = smile_cascade.detectMultiScale(roi_gray, 1.8, 20)
            eyes = eye_cascade.detectMultiScale(roi_gray, 1.1, 10)
            # Heuristic rules for more emotions
            if len(smiles) > 0 and len(eyes) >= 2:
                emotion = 'happy'
            elif len(smiles) == 0 and len(eyes) >= 2:
                # Eyes wide open, no smile: could be surprised or anxious
                # Use aspect ratio of face to guess surprise (taller face)
                aspect_ratio = h / w if w > 0 else 1
                if aspect_ratio > 1.3:
                    emotion = 'surprised'
                else:
                    emotion = 'anxious'
            elif len(smiles) == 0 and len(eyes) < 2:
                # Eyes not detected, no smile: could be sad or nervous
                if h > w:
                    emotion = 'sad'
                else:
                    emotion = 'nervous'
            elif len(smiles) > 0 and len(eyes) < 2:
                # Smile but eyes not detected: excited (big smile, squinting)
                emotion = 'excited'
            else:
                emotion = 'neutral'
            break  # Only analyze first face per frame for now
        emotions.append(emotion)
    return emotions
