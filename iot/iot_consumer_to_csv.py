import paho.mqtt.client as mqtt
import json
import csv
import os
from datetime import datetime

CSV_FILE = "iot_data.csv"

# Create CSV file with header if not exists
if not os.path.exists(CSV_FILE):
    with open(CSV_FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Timestamp", "Temperature (°C)", "Humidity (%)"])

def on_message(client, userdata, message):
    data = json.loads(message.payload.decode())
    temp = data.get("temperature")
    humidity = data.get("humidity")
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    with open(CSV_FILE, "a", newline="") as f:
        csv.writer(f).writerow([timestamp, temp, humidity])

    print(f"Logged → {timestamp} | Temp: {temp}°C | Humidity: {humidity}%")

client = mqtt.Client()
client.connect("broker.hivemq.com", 1883)

client.subscribe("iot/sensor/data")
client.on_message = on_message

print("📡 Listening for IoT data...")
client.loop_forever()
