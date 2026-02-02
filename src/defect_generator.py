import cv2
import numpy as np
import os
import random

def add_contamination(img):
    h, w = img.shape[:2]
    out = img.copy()
    for _ in range(random.randint(8, 20)):
        x = random.randint(0, w-1)
        y = random.randint(0, h-1)
        r = random.randint(6, 25)
        cv2.circle(out, (x, y), r, (0, 0, 0), -1)
    out = cv2.GaussianBlur(out, (5, 5), 0)
    return out

def seal_blur(img):
    h, w = img.shape[:2]
    out = img.copy()
    # blur top strip (simulate seal defect)
    top = out[0:int(h*0.18), :]
    top = cv2.GaussianBlur(top, (21, 21), 0)
    out[0:int(h*0.18), :] = top
    return out

def print_shift(img):
    h, w = img.shape[:2]
    out = np.zeros_like(img)
    tx = random.randint(-25, 25)
    ty = random.randint(-25, 25)
    M = np.float32([[1, 0, tx], [0, 1, ty]])
    shifted = cv2.warpAffine(img, M, (w, h), borderMode=cv2.BORDER_REFLECT)
    # blend to make it look like misalignment/ghosting
    out = cv2.addWeighted(img, 0.6, shifted, 0.4, 0)
    return out

DEFECT_FUNCS = {
    "contamination": add_contamination,
    "seal_defect": seal_blur,
    "print_misalignment": print_shift,
}

def generate_defects(input_path, out_dir="data/defective", n=5):
    os.makedirs(out_dir, exist_ok=True)
    img = cv2.imread(input_path)
    if img is None:
        raise ValueError(f"Could not read image: {input_path}")

    saved = []
    defect_names = list(DEFECT_FUNCS.keys())

    for i in range(n):
        defect = random.choice(defect_names)
        out = DEFECT_FUNCS[defect](img)
        base = os.path.splitext(os.path.basename(input_path))[0]
        out_path = os.path.join(out_dir, f"{base}_{defect}_{i}.jpg")
        cv2.imwrite(out_path, out)
        saved.append(out_path)

    return saved

if __name__ == "__main__":
    # Replace with any captured image path
    sample = "data/raw/sample.jpg"
    print(generate_defects(sample, n=5))
