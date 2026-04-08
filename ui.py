import cv2
import numpy as np

def draw_ui(img, length, x1, y1, x2, y2):
    vol_bar = np.interp(length, [30, 200], [400, 150])
    vol_per = np.interp(length, [30, 200], [0, 100])

    # Volume bar
    cv2.rectangle(img, (50, 150), (85, 400), (0, 255, 0), 3)
    cv2.rectangle(img, (50, int(vol_bar)), (85, 400), (0, 255, 0), cv2.FILLED)

    # Percentage
    cv2.putText(img, f'{int(vol_per)} %', (40, 450),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    # Draw points + line
    cv2.circle(img, (x1, y1), 10, (255, 0, 0), cv2.FILLED)
    cv2.circle(img, (x2, y2), 10, (255, 0, 0), cv2.FILLED)
    cv2.line(img, (x1, y1), (x2, y2), (255, 0, 0), 3)

    return img