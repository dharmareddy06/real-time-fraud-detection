from kafka import KafkaConsumer
import json
from model.fraud_predictor import predict_fraud
from database.mongo_db import save_transaction
from model.behavior_model import behavior_risk

consumer = KafkaConsumer(
    "transactions",
    bootstrap_servers="localhost:9092",
    auto_offset_reset="latest",
    value_deserializer=lambda x: json.loads(x.decode("utf-8"))
)

print("Fraud Detection Consumer Started")

for message in consumer:

    transaction = message.value

    amount = transaction["amount"]

    ml_prob, risk_level = predict_fraud(amount)

    behavior_score = behavior_risk(transaction)

    final_score = (ml_prob * 0.6) + (behavior_score * 0.4)
    if final_score > 0.6:
        risk = "HIGH"
    elif final_score > 0.3:
        risk = "MEDIUM"
    else:
        risk = "LOW"

    transaction["ml_probability"] = float(ml_prob)
    transaction["behavior_score"] = behavior_score
    transaction["final_score"] = final_score
    transaction["risk"] = risk

    save_transaction(transaction)

    print("Transaction:", transaction)
    print("Fraud Probability:", ml_prob)
    print("Risk Level:", risk)

    if risk == "HIGH":
        print("🚨 FRAUD ALERT 🚨")

    print("-"*40)