import numpy as np
import random

def predict_fire(image):
    arr = np.array(image)

    red = arr[:, :, 0].mean()
    green = arr[:, :, 1].mean()

    score = 0
    if red / (green + 1e-5) > 1.1:
        score += 50
    if arr.mean() > 100:
        score += 30

    if score > 50:
        return "FIRE", random.uniform(70, 95)
    else:
        return "NO FIRE", random.uniform(70, 95)