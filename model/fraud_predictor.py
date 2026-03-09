import joblib
import pandas as pd

model = joblib.load("model/fraud_model.pkl")

def predict_fraud(amount):

    features = pd.DataFrame([[amount]], columns=["Amount"])

    prob = model.predict_proba(features)[0][1]

    if prob > 0.7:
        risk = "HIGH"
    elif prob > 0.3:
        risk = "MEDIUM"
    else:
        risk = "LOW"

    return prob, risk