import cv2
import serial
import queue
import sounddevice as sd
from vosk import Model, KaldiRecognizer
import json

# Serial port setup: replace 'COM3' with your Pico's port
ser = serial.Serial('COM3', 115200)

# Load the face cascade classifier
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

# Load vosk model
model = Model("vosk-model-small-en-us-0.15")
recognizer = KaldiRecognizer(model, 16000)

# Audio capture queue
audio_queue = queue.Queue()

SECRET_COMMAND = "open door"  # your secret voice command

def audio_callback(indata, frames, time, status):
    audio_queue.put(bytes(indata))

# Start video capture
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("Cannot open webcam")
    exit()

face_detected = False
access_granted = False

# Start audio stream
stream = sd.RawInputStream(samplerate=16000, blocksize=8000, dtype='int16', channels=1, callback=audio_callback)
stream.start()

print("Smart Door Lock System is running... Press 'a' to exit.")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Face detection
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

    # Handle face detection state
    if len(faces) > 0:
        if not face_detected:
            ser.write(b'DETECTED\n')
            print("Face detected! Sent: DETECTED")
            face_detected = True
    else:
        if face_detected:
            ser.write(b'OFF\n')
            print("No face detected. Sent: OFF")
            face_detected = False
            access_granted = False

    # Process audio only if face detected and not yet granted access
    if face_detected and not access_granted:
        while not audio_queue.empty():
            data = audio_queue.get()
            if recognizer.AcceptWaveform(data):
                result = json.loads(recognizer.Result())
                text = result.get('text', '')
                print("Recognized speech:", text)
                if SECRET_COMMAND in text.lower():
                    ser.write(b'ACCESS\n')
                    print("Access granted! Sent: ACCESS")
                    access_granted = True
                    break

    # Draw rectangles around faces
    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)

    cv2.imshow("Smart Door Lock Feed", frame)

    # Press q to quit
    if cv2.waitKey(1) & 0xFF == ord('a'):
        break

# Cleanup
stream.stop()
stream.close()
cap.release()
cv2.destroyAllWindows()
ser.close()
