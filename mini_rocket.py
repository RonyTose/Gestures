import time
import cv2
import mediapipe as mp
import pyautogui
from mediapipe.tasks.python.vision import GestureRecognizer, GestureRecognizerOptions
from mediapipe.tasks.python import BaseOptions

options = GestureRecognizerOptions(
    base_options=BaseOptions(model_asset_path="gesture_recognizer.task"),
    num_hands=1
)
recognizer = GestureRecognizer.create_from_options(options)

cap = cv2.VideoCapture(0)
    
current_key = None
last_pause_time = 0
last_restart_time = 0

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)
    result = recognizer.recognize(mp_image)

    gesture = "None"
    key_to_press = None
    
    if result.gestures:
        gesture = result.gestures[0][0].category_name
        
        # go up
        if gesture in ("Thumb_Up", "Pointing_Up"):
            key_to_press = 'up'
            
        # go left
        elif gesture == "Open_Palm":
            key_to_press = 'left'
            
        # go down
        elif gesture == "Thumb_Down":
            key_to_press = 'down'
            
        # go right
        elif gesture == "Closed_Fist":
            key_to_press = 'right'
            
        # rotate right
        elif gesture == "Victory":
            current_time = time.time()
            if current_time - last_pause_time > 2.0:
                pyautogui.press('p')
                last_pause_time = current_time
                
        # rotate left
        elif gesture == "ILoveYou":
            current_time = time.time()
            if current_time - last_restart_time > 2.0:
                pyautogui.press('q')
                last_restart_time = current_time

    if key_to_press != current_key:
        if current_key:
            pyautogui.keyUp(current_key)
        if key_to_press:
            pyautogui.keyDown(key_to_press)
        current_key = key_to_press

    cv2.putText(frame, "Gesture: " + gesture, (10, 30), 
                cv2.FONT_HERSHEY_PLAIN, 2, (0, 255, 0), 2)
    cv2.putText(frame, "Key: " + str(current_key), (10, 70), 
                cv2.FONT_HERSHEY_PLAIN, 2, (255, 0, 0), 2)

    cv2.imshow('Armor Games Controller', frame)

    if cv2.waitKey(1) == 27:
        break

if current_key:
    pyautogui.keyUp(current_key)

cap.release()
cv2.destroyAllWindows()
