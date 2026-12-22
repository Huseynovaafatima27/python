
import cv2

# Üz aşkarlama modelini yükləyirik
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)

# Kameranı açırıq
camera = cv2.VideoCapture(0)

while True:
    ret, frame = camera.read()

    if not ret:
        print("Kamera acilmadi!")
        break

    # Görüntünü boz rəngə çeviririk
    gray = cv2.cvtColor(
        frame, cv2.COLOR_BGR2GRAY
    )

    # Üzləri aşkar edirik
    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(30, 30)
    )

    # Üzlərin ətrafında çərçivə çəkirik
    for (x, y, w, h) in faces:
        cv2.rectangle(
            frame,
            (x, y),
            (x+w, y+h),
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            "Face Detected",
            (x, y-10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

    cv2.imshow("Face Detection System", frame)

    # ESC duymesi ile dayandir
    if cv2.waitKey(1) == 27:
        break

camera.release()
cv2.destroyAllWindows()
