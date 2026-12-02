#Created by Ethan Trombley

"""
This is a passion project where I use sign language to send commands to a game essentially acting as a controller.
The game of my choosing to will be Stardew Valley to test this code

"""

import cv2
import mediapipe as mp

cv = cv2.VideoCapture(0)

width = int(cv.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cv.get(cv2.CAP_PROP_FRAME_HEIGHT))

while True:
    ret, frame = cv.read()

    cv2.imshow('Camera', frame)

    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    
    if cv2.getWindowProperty('Camera', cv2.WND_PROP_VISIBLE) < 1:
        break

cv.release()
cv2.destroyAllWindows()