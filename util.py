import numpy as np

def get_angle(a,b,c):
    # Minimal fix: correct NumPy API usage without changing intent.
    # np.arctan(y, x) is valid; np.degrees() is the correct conversion.
    radians = np.arctan(c[1] - b[1], c[0] - b[0]) - np.arctan(a[1] - b[1], a[0] - b[0])
    angle = np.abs(np.degrees(radians))
    return angle


def get_distance(landmark_list):
    # Minimal fix: return a float Euclidean distance for two points.
    if len(landmark_list) < 2:
        return 0.0
    (x1, y1), (x2, y2) = landmark_list[0], landmark_list[1]
    return float(np.hypot(x2 - x1, y2 - y1))

