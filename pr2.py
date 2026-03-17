import network
import usocket as socket
import ujson
import uasyncio as asyncio
import machine
import dht
import time

# Setup (adjust pins for your board)
dht_sensor = dht.DHT11(machine.Pin(4))
ldr_pin = machine.Pin(17, machine.Pin.IN)
pir_pin = machine.Pin(27, machine.Pin.IN)
red_led = machine.Pin(22, machine.Pin.OUT)
green_led = machine.Pin(23, machine.Pin.OUT)

wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect('NP', 'virendra')  # Set your WiFi
while not wlan.isconnected():
    time.sleep(1)
print('IP:', wlan.ifconfig()[0])

html = """
<!DOCTYPE html>
<html><body>
<h1>Smart Room</h1>
<p>ID: {id}</p><p>Temp: {temp}C</p><p>Hum: {hum}%</p><p>Light: {light}</p><p>Motion: {motion}</p><p>Status: {status}</p>
<meta http-equiv="refresh" content="3">
</body></html>
"""

async def serve_client(reader, writer):
    request = await reader.read(1024)
    request_line = request.decode().split('\n')[0]
    if 'GET /' in request_line:
        try:
            dht_sensor.measure()
            temp = dht_sensor.temperature()
            hum = dht_sensor.humidity()
        except:
            temp = hum = 'Failed'
        light = ldr_pin.value()
        motion = pir_pin.value()
        if light == 0 and motion == 1:
            red_led.on()
            green_led.off()
            status = "RED ON"
        else:
            green_led.on()
            red_led.off()
            status = "GREEN ON"
        data = {'id':'MPY','temp':temp,'hum':hum,'light':light,'motion':motion,'status':status}
        response = html.format(**data)
    else:
        response = '404'
    writer.write('HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\n' + response)
    await writer.drain()
    await writer.aclose()
    await reader.aclose()

async def main():
    s = socket.socket()
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind(('', 80))
    s.listen(5)
    print('Server on http://' + wlan.ifconfig()[0])
    while True:
        reader, writer = await s.accept()
        asyncio.create_task(serve_client(reader, writer))

asyncio.run(main())
