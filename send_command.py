import serial
import time

ser = serial.Serial('COM3', 115200, timeout=1)  # replace COM3 with your Pico's port

try:
    while True:
        cmd = input("Enter command (DETECTED, ACCESS, OFF): ").strip()
        if cmd in ["DETECTED", "ACCESS", "OFF"]:
            ser.write((cmd + '\n').encode())
            print(f"Sent command: {cmd}")
        else:
            print("Invalid command, try again.")
except KeyboardInterrupt:
    ser.close()
    print("Serial connection closed.")
