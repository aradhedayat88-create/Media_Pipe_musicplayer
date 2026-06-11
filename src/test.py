import mediapipe as mp
import cv2

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1)
draw_utils = mp.solutions.drawing_utils
fingers = []


cap = cv2.VideoCapture(0)

while True:

    succes, frame = cap.read()
    if not succes:
        break

    frameRGB = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(frameRGB)

    if result.multi_hand_landmarks:

        for hand in result.multi_hand_landmarks:

            draw_utils.draw_landmarks(frame, hand, mp_hands.HAND_CONNECTIONS)

            landmarks = hand.landmark

            fingers = []

            fingers.append(landmarks[4].x < landmarks[3].x)
            fingers.append(landmarks[8].y < landmarks[6].y)
            fingers.append(landmarks[12].y < landmarks[10].y)
            fingers.append(landmarks[16].y < landmarks[14].y)
            fingers.append(landmarks[20].y < landmarks[18].y)

            match fingers:

                case [False, True, True, False, False]:
                    print("Victory")

                case [True, True, True, True, True]:
                    print("Open Hand")

                case[False, False, False, False, False]:
                    print("Fist")
                
                case[False, False, True, False, False]:
                    print("Fuck")
                
                case[True, True, False, False, True]:
                    print("Spider-Man")
                
                case[False, False, True, True, True]:
                    print("Soolakhi")


    cv2.imshow('Camera ', frame)
    cv2.waitKey(1)

cap.release()
cv2.destroyAllWindows()
