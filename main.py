import cv2
import numpy as np
import pyautogui

from hand_tracking import HandTracker
from volume_control import VolumeControl
from ui import draw_ui
from utils import FPS


def main():
    cap = cv2.VideoCapture(0)

    tracker = HandTracker()
    vol_ctrl = VolumeControl()
    fps_counter = FPS()

    screen_w, screen_h = pyautogui.size()

    mode = "VOLUME"
    control_active = False
    max_detected = 0

    while True:
        success, img = cap.read()
        if not success:
            break

        img = cv2.flip(img, 1)

        img, lm_list = tracker.find_hands(img)

        if len(lm_list) != 0:
            try:
                # Thumb (4) and Index (8)
                x1, y1, z1 = lm_list[4][1], lm_list[4][2], lm_list[4][3]
                x2, y2, z2 = lm_list[8][1], lm_list[8][2], lm_list[8][3]

                # 🔹 3D Distance
                length = ((x2 - x1)**2 + (y2 - y1)**2 + ((z2 - z1) * 1000)**2) ** 0.5

                # =======================
                # 🔊 VOLUME MODE
                # =======================
                if mode == "VOLUME":

                    # Learn max distance dynamically
                    max_detected = max(max_detected, length)

                    if max_detected > 50:
                        mapped_length = np.interp(length, [20, max_detected * 0.9], [0, 100])
                    else:
                        mapped_length = 0

                    # Pinch detection
                    if length < 40:
                        control_active = True
                    elif length > 60:
                        control_active = False

                    if control_active:
                        vol = np.interp(
                            mapped_length,
                            [0, 100],
                            [vol_ctrl.vol_min, vol_ctrl.vol_max]
                        )
                        vol_ctrl.volume.SetMasterVolumeLevel(vol, None)
                        status = "ADJUSTING"
                    else:
                        status = "LOCKED"

                    img = draw_ui(img, length, x1, y1, x2, y2)

                    cv2.putText(img, status, (50, 50),
                                cv2.FONT_HERSHEY_SIMPLEX, 1,
                                (0, 255, 0) if status == "ADJUSTING" else (0, 0, 255), 2)

                # =======================
                # 🖱️ MOUSE MODE
                # =======================
                elif mode == "MOUSE":

                    h, w, _ = img.shape

                    # Cursor movement
                    screen_x = np.interp(x2, [0, w], [0, screen_w])
                    screen_y = np.interp(y2, [0, h], [0, screen_h])
                    pyautogui.moveTo(screen_x, screen_y)

                    # Click gesture
                    if length < 30:
                        pyautogui.click()
                        cv2.putText(img, "CLICK", (50, 100),
                                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

                # 🔹 Show mode
                cv2.putText(img, f"MODE: {mode}", (300, 50),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 0), 2)

            except:
                pass

        # 🔹 FPS
        fps = fps_counter.get_fps()
        cv2.putText(img, f'FPS: {fps}', (450, 100),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)

        # 🔹 Show window
        cv2.imshow("Gesture Control System", img)

        # 🔥 IMPORTANT: Proper key handling
        key = cv2.waitKey(10)

        print("Key pressed:", key)  # debug

        if key == ord('v'):
            print("Switching to VOLUME")
            mode = "VOLUME"

        elif key == ord('m'):
            print("Switching to MOUSE")
            mode = "MOUSE"

        elif key == 27:  # ESC key
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()