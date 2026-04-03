def analyze_gestures(frames):
    # Simple gesture proxy: count frames with significant difference (movement)
    import cv2
    gestures = []
    prev_gray = None
    for frame in frames:
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        if prev_gray is not None:
            diff = cv2.absdiff(prev_gray, gray)
            movement = (diff > 30).sum()
            if movement > 5000:
                gestures.append('detected')
            else:
                gestures.append('none')
        else:
            gestures.append('none')
        prev_gray = gray
    return gestures
