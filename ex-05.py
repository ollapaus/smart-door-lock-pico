import network
import time

wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect("realme C65 5G", "colours")

for i in range(20):
    if wlan.isconnected():
        print("Connected:", wlan.ifconfig())
        break
    print("Trying...")
    time.sleep(1)
else:
    print("Failed to connect")
