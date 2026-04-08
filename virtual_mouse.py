import cv2
import numpy as np
import pyautogui

from hand_tracking import HandTracker
from utils import calculate_distance

# Screen size
screen_w, screen_h = pyautogui.size()

cap = cv2.VideoCapture(0)
tracker = HandTracker()

while True:
    success, img = cap.read()
    img = cv2.flip(img, 1)

    img, lm_list = tracker.find_hands(img)

    if len(lm_list) != 0:
        try:
            # Index finger tip
            x1, y1 = lm_list[8][1], lm_list[8][2]

            # Convert to screen coords
            h, w, _ = img.shape
            screen_x = np.interp(x1, [0, w], [0, screen_w])
            screen_y = np.interp(y1, [0, h], [0, screen_h])

            # Move mouse
            pyautogui.moveTo(screen_x, screen_y)

            # Thumb tip
            x2, y2 = lm_list[4][1], lm_list[4][2]

            # Distance for click
            length = calculate_distance(x1, y1, x2, y2)

            # Click gesture
            if length < 30:
                pyautogui.click()
                cv2.putText(img, "CLICK", (50, 100),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

        except:
            pass

    cv2.imshow("Virtual Mouse", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()