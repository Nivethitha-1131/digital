import cv2
import numpy as np

def hog_features(img_bgr, size=(128, 128)):
    img = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    img = cv2.resize(img, size)

    hog = cv2.HOGDescriptor(
        _winSize=size,
        _blockSize=(32, 32),
        _blockStride=(16, 16),
        _cellSize=(16, 16),
        _nbins=9
    )
    feat = hog.compute(img)
    return feat.flatten().astype(np.float32)
