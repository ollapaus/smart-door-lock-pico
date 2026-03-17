from machine import Pin
import sys

red_led = Pin(14, Pin.OUT)
green_led = Pin(15, Pin.OUT)
buzzer = Pin(16, Pin.OUT)

# Turn all off initially
red_led.off()
green_led.off()
buzzer.off()

while True:
    command = sys.stdin.readline().strip()

    if command == "DETECTED":
        red_led.on()
        buzzer.on()    # Turn buzzer ON with red LED (alert)
        green_led.off()

    elif command == "ACCESS":
        green_led.on()
        buzzer.off()    # Turn buzzer OFF with green LED (access granted)
        red_led.off()

    elif command == "OFF":
        red_led.off()
        green_led.off()
        buzzer.off()    # Turn buzzer OFF in idle/off state
