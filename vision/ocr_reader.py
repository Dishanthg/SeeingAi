import cv2
import pytesseract

# Set path (CHANGE if different)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def read_text():
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        return "Camera not accessible"

    print("Press SPACE to capture image")

    while True:
        ret, frame = cap.read()
        cv2.imshow("Camera - Press SPACE", frame)

        key = cv2.waitKey(1)

        if key == 32:  # SPACE key
            break
        elif key == 27:  # ESC
            cap.release()
            cv2.destroyAllWindows()
            return "Cancelled"

    cap.release()
    cv2.destroyAllWindows()

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    text = pytesseract.image_to_string(gray)

    if text.strip() == "":
        return "No text detected"

    return text