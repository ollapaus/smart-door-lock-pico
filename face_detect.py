import cv2
import serial
import time

# Set up serial communication with Pico; replace 'COM3' with your port
ser = serial.Serial('COM3', 115200, timeout=1)

# Load Haar Cascade for face detection
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

# Start video capture
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Could not open webcam.")
    exit()

face_detected = False

while True:
    ret, frame = cap.read()
    if not ret:
        print("Error: Failed to read frame from webcam.")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

    # If face(s) detected
    if len(faces) > 0:
        if not face_detected:
            ser.write(b'DETECTED\n')  # Send command once when face is first detected
            print("Sent: DETECTED")
            face_detected = True
    else:
        if face_detected:
            ser.write(b'OFF\n')  # Send OFF command when no face
            print("Sent: OFF")
            face_detected = False

    # Draw rectangles around faces
    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

    cv2.imshow('Face Detection', frame)

    # Exit when 'q' pressed
    if cv2.waitKey(1) & 0xFF == ord('a'):
        break

cap.release()
cv2.destroyAllWindows()
ser.close()
