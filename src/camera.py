import cv2
import os
from datetime import datetime

def capture_image(save_dir="data/raw"):
    os.makedirs(save_dir, exist_ok=True)
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        raise RuntimeError("Camera not accessible. Close other apps using camera and try again.")

    print("Press 'c' to capture, 'q' to quit.")
    saved_path = None

    while True:
        ret, frame = cap.read()
        if not ret:
            continue

        # ✅ FIX: Flip frame horizontally (mirror correction)
        frame_flipped = cv2.flip(frame, 1)

        # Show corrected preview
        cv2.imshow("Digital QC Twin - Camera", frame_flipped)
        key = cv2.waitKey(1) & 0xFF

        if key == ord("c"):
            ts = datetime.now().strftime("%Y%m%d_%H%M%S")
            saved_path = os.path.join(save_dir, f"capture_{ts}.jpg")

            # ✅ Save the flipped image
            cv2.imwrite(saved_path, frame_flipped)
            print(f"Saved: {saved_path}")
            break

        if key == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()
    return saved_path

if __name__ == "__main__":
    capture_image()