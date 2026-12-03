#AMELIA KARJALAINEN
#26.11.2026
#Assignment 5: The Pico Program

import socket, time, network
from machine import Pin, PWM
import dht
from umqtt.simple import MQTTClient

#set variables
sensor = dht.DHT22(Pin(21))
led = Pin("LED", Pin.OUT)

#connect to wi-fi
SSID = "NANANET"
PASSWORD = "Kakkanaama123"

wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect(SSID, PASSWORD)

print("Connecting to network...")

while not wlan.isconnected():
    time.sleep(1)

ip = wlan.ifconfig()[0]
print("IP-address:", ip)

#connect to MQTT broker
client = MQTTClient(
    b"picow",
    "iot.research.hamk.fi",
    keepalive=60
)
client.connect()

#create a HTTP server
addr = socket.getaddrinfo("0.0.0.0", 80)[0][-1]
server = socket.socket()
server.bind(addr)
server.listen(1)

print("HTTP server running")

while True:
    conn, addr = server.accept()

    request = conn.recv(1024).decode()

    html = """
<html>
  <body>
    <h1>Pico W</h1>
    <p>IP address: """ + ip + """</p>
    <p><a href="/send"><button style="height:200px;width:500px">Send measurements to MQTT</button></a></p>
  </body>
</html>
"""
    if "GET /send" in request:
        sensor.measure()

        temperature = sensor.temperature()
        humidity = sensor.humidity()

        client.publish(
            b"HAMK/Fo/DHT22/2607543/temperature",
            str(temperature)
        )

        client.publish(
            b"HAMK/Fo/DHT22/2607543/humidity",
            str(humidity)
        )

        led.on()
        time.sleep(0.5)
        led.off()
        
        print("MQTT message sent")

    conn.send("HTTP/1.1 200 OK\r\n")
    conn.send("Content-Type: text/html\r\n\r\n")
    conn.send(html)
    
    conn.close()

