import os
import cv2
import numpy as np
import joblib
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
from src.features import hog_features

def load_folder(folder, label):
    X, y = [], []
    for f in os.listdir(folder):
        if f.lower().endswith((".jpg", ".jpeg", ".png")):
            path = os.path.join(folder, f)
            img = cv2.imread(path)
            if img is None:
                continue
            X.append(hog_features(img))
            y.append(label)
    return X, y

def train():
    good_dir = "data/good"
    bad_dir = "data/defective"

    Xg, yg = load_folder(good_dir, 0)  # 0 = good
    Xb, yb = load_folder(bad_dir, 1)  # 1 = defective

    X = np.array(Xg + Xb)
    y = np.array(yg + yb)

    if len(X) < 20:
        raise RuntimeError("Not enough images. Add more good/defective samples first.")

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    model = LogisticRegression(max_iter=2000)
    model.fit(X_train, y_train)

    preds = model.predict(X_test)
    print(classification_report(y_test, preds, target_names=["GOOD", "DEFECTIVE"]))

    os.makedirs("outputs", exist_ok=True)
    joblib.dump(model, "outputs/qc_model.joblib")
    print("Saved model: outputs/qc_model.joblib")

if __name__ == "__main__":
    train()
