import mediapipe as mp
import cv2
from time import sleep, time


mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1)
draw_utils = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

finger_counter = 0

counter = 0
is_counting = False
last_time = 0
delay = 1


while True:

    success, frame = cap.read()
    if not success:
        break

    finger_counter = 0
    count = 0

    frameRGB = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(frameRGB)

    if result.multi_hand_landmarks:

        for hand in result.multi_hand_landmarks:

            draw_utils.draw_landmarks(frame, hand, mp_hands.HAND_CONNECTIONS)

            landmarks = hand.landmark

            victory_gesture = landmarks[8].y < landmarks[6].y and landmarks[12].y < landmarks[10].y and \
                landmarks[16].y > landmarks[14].y and landmarks[20].y > landmarks[18].y and \
                landmarks[4].x < landmarks[3].x

            if victory_gesture and not is_counting:
                is_counting = True
                counter = 1
                last_time = time()
            if is_counting:
                current_time = time()
                if current_time - last_time >= delay:
                    counter += 1
                    last_time = current_time
                    if counter > 5:
                        is_counting = False
                        counter = 0

    cv2.putText(frame, str(counter), (250, 250),
                cv2.FONT_HERSHEY_DUPLEX, 5, (0, 255, 0), 10)

    cv2.imshow('Victory counter', frame)
    cv2.waitKey(1)

cap.release()
cv2.destroyAllWindows()
