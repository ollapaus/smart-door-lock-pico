import os
import serial
import queue
import sounddevice as sd
from vosk import Model, KaldiRecognizer

# Serial port setup (change 'COM3')
ser = serial.Serial('COM3', 115200)

# Load your Vosk model path
model_path = "./vosk-model-small-en-us-0.15"
model = Model(model_path)

# Set up recognizer
recognizer = KaldiRecognizer(model, 16000)

# Audio capture queue
q = queue.Queue()

def callback(indata, frames, time, status):
    q.put(bytes(indata))

# Secret keyword to activate
SECRET_COMMAND = "open sesame"

with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype='int16', channels=1, callback=callback):
    print("Listening for voice command...")
    while True:
        data = q.get()
        if recognizer.AcceptWaveform(data):
            result = recognizer.Result()
            import json
            text = json.loads(result).get('text', '')
            print(f"Heard: {text}")
            if SECRET_COMMAND in text.lower():
                print("Secret command detected! Sending ACCESS to Pico")
                ser.write(b'ACCESS\n')  # send ACCESS to Pico
            else:
                ser.write(b'OFF\n')  # no access
