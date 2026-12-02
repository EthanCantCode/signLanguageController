#Created by Ethan Trombley

"""
This is a passion project where I use sign language to send commands to a game essentially acting as a controller.
The game of my choosing to will be Stardew Valley to test this code

"""
import time
import cv2
import mediapipe as mp
import numpy as np

BaseOptions = mp.tasks.BaseOptions
HandLandmarker = mp.tasks.vision.HandLandmarker
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
VisionRunningMode = mp.tasks.vision.RunningMode

options = HandLandmarkerOptions(
    base_options=BaseOptions(model_asset_path="hand_landmarker.task"),
    running_mode=VisionRunningMode.VIDEO,
    num_hands=2,
    min_hand_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

points = [
    (0, 1), (1, 2), (2, 3), (3, 4),        # Thumb
    (0, 5), (5, 6), (6, 7), (7, 8),        # Index
    (5, 9), (9, 10), (10, 11), (11, 12),   # Middle
    (9, 13), (13, 14), (14, 15), (15, 16), # Ring
    (13, 17), (17, 18), (18, 19), (19, 20),# Pinky
    (0, 17)                                # Palm base
]

with HandLandmarker.create_from_options(options) as landmarker:
    cv = cv2.VideoCapture(0)

    width = int(cv.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cv.get(cv2.CAP_PROP_FRAME_HEIGHT))

    img = np.zeros((500, 500, 3), dtype="uint8")

    start = time.monotonic()

    while True:
        ret, frame = cv.read()
        if not ret:                
            break

        frame = cv2.flip(frame, 1)
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        mpImage = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)

        timestamp = int((time.monotonic() - start) * 1000)

        result = landmarker.detect_for_video(mpImage, timestamp)
        print(result.hand_landmarks)

        cv2.circle(img, (350, 300), 60, (0, 0, 250), 1)




        
        cv2.imshow('Camera', frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break


cv.release()
cv2.destroyAllWindows()