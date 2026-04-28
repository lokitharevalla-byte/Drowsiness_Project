import cv2
from detector import detect

def run():
    cap = cv2.VideoCapture(0)

    print("🚗 Running Drowsiness Detection... Press Q to stop")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame, sleep_count, ages = detect(frame)

        cv2.imshow("Drowsiness Detection", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

    # FINAL OUTPUT (FIXED)
    print("\n===== FINAL OUTPUT =====")
    print("Sleeping People:", sleep_count)
    print("All Ages Detected:", ages)

    if sleep_count > 0:
        print("⚠ ALERT: DRIVER DROWSY!")
    else:
        print("✔ ALL CLEAR")

if __name__ == "__main__":
    run()