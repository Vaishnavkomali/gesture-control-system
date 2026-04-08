import numpy as np
import time

# 🔹 Distance between two points
def calculate_distance(x1, y1, x2, y2):
    return np.hypot(x2 - x1, y2 - y1)


# 🔹 Map value from one range to another
def map_range(value, in_min, in_max, out_min, out_max):
    return np.interp(value, [in_min, in_max], [out_min, out_max])


# 🔹 FPS calculator (smooth)
class FPS:
    def __init__(self):
        self.p_time = 0

    def get_fps(self):
        c_time = time.time()
        fps = 1 / (c_time - self.p_time) if self.p_time != 0 else 0
        self.p_time = c_time
        return int(fps)