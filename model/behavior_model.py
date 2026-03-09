from collections import defaultdict
import time

user_last_location = {}
user_last_device = {}
user_last_time = defaultdict(float)

def behavior_risk(transaction):

    risk_score = 0

    user = transaction.get("user_id", transaction["transaction_id"])
    location = transaction["location"]
    device = transaction["device"]

    current_time = time.time()

    if user in user_last_location:

        if user_last_location[user] != location:
            risk_score += 0.4

    if user in user_last_device:

        if user_last_device[user] != device:
            risk_score += 0.3

    if current_time - user_last_time[user] < 5:
        risk_score += 0.5

    user_last_location[user] = location
    user_last_device[user] = device
    user_last_time[user] = current_time

    return risk_score