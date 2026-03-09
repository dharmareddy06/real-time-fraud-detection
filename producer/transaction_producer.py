from kafka import KafkaProducer
import json
import time
import random

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

locations = ["Delhi","Mumbai","Hyderabad","Chennai"]
devices = ["mobile","web","atm"]

while True:

    transaction = {
        "transaction_id": random.randint(1000,9999),
        "user_id": f"user_{random.randint(1,20)}",
        "amount": random.randint(100,20000),
        "location": random.choice(locations),
        "device": random.choice(devices)
    }

    producer.send("transactions", transaction)

    print("Sent:", transaction)

    time.sleep(2)