import cv2
import mediapipe as mp
import math
import pyautogui

mp_hands = mp.solutions.hands
hands = mp_hands.Hands()
mp_drawing = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

dragging = False
last_x, last_y = None, None

while True:
    ok, img = cap.read()
    if not ok:
        break

    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(imgRGB)

    if results.multi_hand_landmarks:
        hand = results.multi_hand_landmarks[0]
        mp_drawing.draw_landmarks(img, hand, mp_hands.HAND_CONNECTIONS)

        t = hand.landmark[4]   # thumb
        i = hand.landmark[8]   # index
        cx = hand.landmark[9].x
        cy = hand.landmark[9].y

        dist = math.dist([t.x, t.y], [i.x, i.y])

        # pinch start
        if dist < 0.04 and not dragging:
            pyautogui.mouseDown(button='middle')
            dragging = True
            last_x, last_y = cx, cy

        # pinch end
        if dist >= 0.04 and dragging:
            pyautogui.mouseUp(button='middle')
            dragging = False
            last_x, last_y = None, None

        # dragging
        if dragging and last_x is not None:
            dx = (cx - last_x) * 1200
            dy = (cy - last_y) * 1200
            pyautogui.moveRel(dx, dy, duration=0)
            last_x, last_y = cx, cy

    cv2.imshow("HUD AI", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
