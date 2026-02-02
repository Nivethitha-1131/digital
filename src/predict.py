import cv2
import joblib
import numpy as np
from src.features import hog_features

MODEL_PATH = "outputs/qc_model.joblib"

def detect_physical_damage(img_path):
    model = joblib.load(MODEL_PATH)
    img = cv2.imread(img_path)

    feat = hog_features(img).reshape(1, -1)
    proba = model.predict_proba(feat)[0]
    pred = proba.argmax()
    conf = float(proba[pred])

    label = "DEFECTIVE" if pred == 1 else "GOOD"

    # ---- SIMPLE DEFECT SIGNALS (used by GenAI) ----
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 80, 160)

    edge_density = edges.mean()
    blur_score = cv2.Laplacian(gray, cv2.CV_64F).var()

    defect_signals = {
        "edge_damage": edge_density > 20,
        "seal_blur": blur_score < 120,
        "surface_irregularity": edge_density > 35
    }

    return label, conf, defect_signals
