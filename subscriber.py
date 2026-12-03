#AMELIA KARJALAINEN
#03.12.2026
#Assignment 5: subscribe and read the MQTT topics

from paho.mqtt import client

#Subscribe to MQTT
BROKER = "iot.research.hamk.fi"
TOPIC = "HAMK/Fo/DHT22/2607543/#"
 
def on_connect(client, userdata, flags, reason_code, properties):
    print("Connected to broker")
    client.subscribe(TOPIC)
 
def on_message(client, userdata, msg):
    print("Topic:", msg.topic)
    print("Message:", msg.payload.decode())
 
client = client.Client(client.CallbackAPIVersion.VERSION2)
 
client.on_connect = on_connect
client.on_message = on_message
 
client.connect(BROKER, 1883, 60)
 
client.loop_forever()
