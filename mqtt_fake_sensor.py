import paho.mqtt.client as mqtt
import json
import random
import time

BROKER = "broker.hivemq.com"
PORT = 1883
TOPIC = "smart_agriculture/data"
CLIENT_ID = "fake_sensor_simulator"

# Create MQTT client
client = mqtt.Client(client_id=CLIENT_ID, protocol=mqtt.MQTTv311)

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print(f"✅ Connected to MQTT broker: {BROKER}")
    else:
        print(f"❌ Failed to connect, return code {rc}")

def connect_mqtt():
    try:
        client.on_connect = on_connect
        client.connect(BROKER, PORT, 60)
        return client
    except Exception as e:
        print(f"❌ Connection error: {e}")
        return None

def publish_data():
    client.loop_start()  # Start the network loop
    
    while True:
        # Simulate random but realistic sensor values
        temperature = round(random.uniform(20, 40), 1)
        humidity = round(random.uniform(30, 90), 1)
        soil_moisture = round(random.uniform(20, 100), 1)

        data = {
            "temperature": temperature,
            "humidity": humidity,
            "soil_moisture": soil_moisture
        }

        json_data = json.dumps(data)
        result = client.publish(TOPIC, json_data)

        # MQTT publish result check
        if result.rc == 0:
            print(f"📤 Sent: {json_data}")
        else:
            print("⚠️ Failed to send message")

        time.sleep(2)

if __name__ == "__main__":
    client = connect_mqtt()
    if client:
        publish_data()
    else:
        print("❌ Could not connect to MQTT broker")