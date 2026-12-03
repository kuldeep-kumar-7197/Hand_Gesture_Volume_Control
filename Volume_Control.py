
import mediapipe as mp
import cv2
import pyautogui
import time  # NEW

my_hands = mp.solutions.hands.Hands(max_num_hands=1)
drawing_utils = mp.solutions.drawing_utils

last_action = 0  # NEW


def process_frame(image):

    global last_action  # NEW

    x1 = y1 = x2 = y2 = 0

    image = cv2.flip(image, 1)

    frame_height, frame_weidth, _ = image.shape

    # Convert BGR into RGB
    rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    # Detect hands
    output = my_hands.process(rgb)
    hands = output.multi_hand_landmarks

    if hands:
        for hand in hands:
            drawing_utils.draw_landmarks(image, hand)

            landmarks = hand.landmark
            for id, landmark in enumerate(landmarks):
                x = int(landmark.x * frame_weidth)
                y = int(landmark.y * frame_height)

                if id == 8:
                    cv2.circle(img=image, center=(x,y),
                               radius=8, color=(0,255,255),
                               thickness=4)
                    x1 = x
                    y1 = y

                if id == 4:
                    cv2.circle(img=image, center=(x,y),
                               radius=8, color=(0,0,255),
                               thickness=4)
                    x2 = x
                    y2 = y

        # NEW: Removed // 4
        dist = ((x2-x1)**2 + (y2-y1)**2)**0.5

        cv2.line(image, (x1,y1), (x2,y2), (0,255,0), 5)

        # NEW: Continuous volume control
        current_time = time.monotonic()

        if current_time - last_action >= 0.2:

            if dist > 100:
                pyautogui.press('volumeup')
                last_action = current_time

            elif dist < 60:
                pyautogui.press('volumedown')
                last_action = current_time

        # NEW: Display finger distance
        cv2.putText(image, f"Distance: {int(dist)}",
                    (20,40), cv2.FONT_HERSHEY_SIMPLEX,
                    1, (0,255,0), 2)

    return image
