#Created by Ethan Trombley

"""
This is a passion project where I use sign language to send commands to a game essentially acting as a controller.
The game of my choosing to will be Stardew Valley to test this code

"""
import time
import cv2
import mediapipe as mp

BaseOptions = mp.tasks.BaseOptions
HandLandmarker = mp.tasks.vision.HandLandmarker
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
VisionRunningMode = mp.tasks.vision.RunningMode

options = HandLandmarkerOptions(
    base_options=BaseOptions(model_asset_path="hand_landmarker.task"),
    running_mode=VisionRunningMode.VIDEO,
    num_hands=2,
)

with HandLandmarker.create_from_options(options) as landmarker:
    cv = cv2.VideoCapture(0)

    width = int(cv.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cv.get(cv2.CAP_PROP_FRAME_HEIGHT))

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
        
        cv2.imshow('Camera', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break


cv.release()
cv2.destroyAllWindows()