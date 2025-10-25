import cv2
import numpy as np
import mediapipe as mp
import pyautogui
import time

# Initialize MediaPipe
mp_hands = mp.solutions.hands 
mp_drawing = mp.solutions.drawing_utils 
hands = mp_hands.Hands(
    max_num_hands=1,  # faster
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

# Initialize camera
cap = cv2.VideoCapture(0)
screen_width, screen_height = pyautogui.size()

# Variables for smooth movement
plocx, plocy = 0, 0
smoothening = 7
last_click_time = 0

# Main loop
while True:
    success, frame = cap.read()
    if not success:
        break

    frame = cv2.flip(frame, 1)
    frame_height, frame_width, _ = frame.shape
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    output = hands.process(rgb_frame)

    if output.multi_hand_landmarks:
        for hand_landmarks in output.multi_hand_landmarks:
            mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            landmarks = hand_landmarks.landmark

            # Index finger tip (8)
            index_x = int(landmarks[8].x * frame_width)
            index_y = int(landmarks[8].y * frame_height)

            # Thumb tip (4)
            thumb_x = int(landmarks[4].x * frame_width)
            thumb_y = int(landmarks[4].y * frame_height)

            # Draw circles
            cv2.circle(frame, (index_x, index_y), 10, (0, 255, 255), -1)
            cv2.circle(frame, (thumb_x, thumb_y), 10, (0, 255, 255), -1)

            # Convert coordinates to screen size
            screen_x = np.interp(index_x, (100, frame_width - 100), (0, screen_width))
            screen_y = np.interp(index_y, (100, frame_height - 100), (0, screen_height))

            # Smooth cursor movement
            clocx = plocx + (screen_x - plocx) / smoothening
            clocy = plocy + (screen_y - plocy) / smoothening
            pyautogui.moveTo(clocx, clocy)
            plocx, plocy = clocx, clocy

            # Distance between thumb and index finger
            distance = np.hypot(thumb_x - index_x, thumb_y - index_y)

            # Click detection (only if enough time has passed)
            if distance < 40:
                if time.time() - last_click_time > 0.8:
                    pyautogui.click()
                    last_click_time = time.time()
                    cv2.putText(frame, 'Click!', (50, 100), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 3)

    # Display window
    cv2.imshow('Virtual Mouse', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Cleanup
cap.release()
cv2.destroyAllWindows()
