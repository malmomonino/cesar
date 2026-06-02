import cv2
import mss
import numpy as np
import time
from PIL import Image

# Load face detector (download haarcascade_frontalface_default.xml from OpenCV GitHub if needed)
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

def blur_region(img, x, y, w, h, intensity=25):
    """Apply blur to a region."""
    roi = img[y:y+h, x:x+w]
    roi = cv2.GaussianBlur(roi, (intensity, intensity), 0)
    img[y:y+h, x:x+w] = roi
    return img

def main():
    print("Beta Blocker Prototype running... Press 'q' to quit.")
    with mss.mss() as sct:
        monitor = sct.monitors[1]  # Primary monitor (change index if needed)
        
        while True:
            start_time = time.time()
            
            # Capture screen
            screenshot = sct.grab(monitor)
            img = np.array(screenshot)
            img = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
            
            # Convert to grayscale for detection
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            
            # Detect faces
            faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))
            
            # Censor detected areas
            for (x, y, w, h) in faces:
                # Option 1: Blur
                img = blur_region(img, x, y, w, h, intensity=35)
                
                # Option 2: Black bar (uncomment)
                # cv2.rectangle(img, (x, y), (x+w, y+h), (0, 0, 0), -1)
                
                # Option 3: Pixelate (simple)
                # pixelate = cv2.resize(img[y:y+h, x:x+w], (w//10, h//10), interpolation=cv2.INTER_LINEAR)
                # pixelate = cv2.resize(pixelate, (w, h), interpolation=cv2.INTER_NEAREST)
                # img[y:y+h, x:x+w] = pixelate
            
            # Show the censored screen (for demo)
            cv2.imshow("Beta Blocker Prototype", img)
            
            # FPS info
            fps = 1 / (time.time() - start_time)
            print(f"FPS: {fps:.1f}", end="\r")
            
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
