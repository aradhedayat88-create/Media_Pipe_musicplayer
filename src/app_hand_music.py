import mediapipe as mp
import cv2
from pygame import mixer, mixer_music
from time import sleep, time

mixer.init()
music_file = "music/4_5899917976613689051 (1).mp3"
mixer_music.load(music_file)

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1)
draw_utils = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

finger_counter = 0

is_playing = False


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

            if victory_gesture:
                if not is_playing:
                    mixer_music.play()
                    is_playing = True
                    print("Music started!")
            else:
                mixer_music.stop()
                is_playing = False

    cv2.imshow('Victory gesture Music player', frame)
    cv2.waitKey(1)

cap.release()
cv2.destroyAllWindows()
