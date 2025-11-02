from flask import Flask, jsonify, render_template
from flask_cors import CORS
import paho.mqtt.client as mqtt
import json
import threading
import os

app = Flask(__name__)
CORS(app)

# Store latest sensor data
sensor_data = {
    "temperature": 25.0,
    "soil_moisture": 50.0,
    "humidity": 60.0,
    "pump": False
}

# MQTT Configuration
BROKER = "broker.hivemq.com"
TOPIC = "smart_agriculture/data"

def on_connect(client, userdata, flags, rc):
    print(f"✅ Connected to MQTT broker with result code {rc}")
    client.subscribe(TOPIC)

def on_message(client, userdata, msg):
    global sensor_data
    try:
        data = json.loads(msg.payload.decode())
        sensor_data.update(data)
        print(f"📥 Received MQTT: {data}")
    except Exception as e:
        print(f"❌ Error processing MQTT message: {e}")

def setup_mqtt():
    try:
        mqtt_client = mqtt.Client()
        mqtt_client.on_connect = on_connect
        mqtt_client.on_message = on_message
        mqtt_client.connect(BROKER, 1883, 60)
        mqtt_client.loop_forever()
    except Exception as e:
        print(f"❌ MQTT connection failed: {e}")

# Start MQTT in a separate thread
mqtt_thread = threading.Thread(target=setup_mqtt)
mqtt_thread.daemon = True
mqtt_thread.start()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/data')
def get_data():
    return jsonify(sensor_data)

if __name__ == '__main__':
    print("🚀 Starting Flask server...")
    print("📊 Dashboard: http://127.0.0.1:5000")
    print("🔗 Data API: http://127.0.0.1:5000/data")
    app.run(debug=True, host='127.0.0.1', port=5000)

@app.route('/control/pump/<state>')
def control_pump(state):
    sensor_data["pump"] = state.lower() == 'on'
    return jsonify({"status": "success", "pump": sensor_data["pump"]})