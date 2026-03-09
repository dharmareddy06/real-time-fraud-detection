import random

def predict_fraud(transaction):

    amount = transaction["amount"]

    # simple rule-based model
    if amount > 15000:
        return 0.9   # high fraud probability

    elif amount > 10000:
        return 0.6

    else:
        return 0.1