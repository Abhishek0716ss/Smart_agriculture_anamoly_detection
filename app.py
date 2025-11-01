from flask import Flask, render_template, jsonify
from flask_mqtt import Mqtt
import random, json, time

app = Flask(__name__)
app.config['MQTT_BROKER_URL'] = 'broker.hivemq.com'
app.config['MQTT_BROKER_PORT'] = 1883
app.config['MQTT_KEEPALIVE'] = 60
app.config['MQTT_TOPIC'] = 'smart_agriculture/data'

mqtt = Mqtt(app)

latest_data = {"temperature": 0, "humidity": 0, "soil_moisture": 0}

@mqtt.on_connect()
def handle_connect(client, userdata, flags, rc):
    print("✅ MQTT connected with code:", rc)
    mqtt.subscribe(app.config['MQTT_TOPIC'])

@mqtt.on_message()
def handle_mqtt_message(client, userdata, message):
    global latest_data
    payload = json.loads(message.payload.decode())
    latest_data = payload
    print("📥 Received:", payload)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/data')
def data():
    return jsonify(latest_data)

if __name__ == '__main__':
    app.run(debug=True)
