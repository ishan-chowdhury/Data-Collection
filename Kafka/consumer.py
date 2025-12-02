from kafka import KafkaConsumer
import json

consumer = KafkaConsumer(
    "books",
    bootstrap_servers="localhost:9092",
    auto_offset_reset="earliest",
    value_deserializer=lambda v: json.loads(v.decode("utf-8"))
)

print("Listening for streaming book data...\n")

for msg in consumer:
    print("Received:", msg.value)
