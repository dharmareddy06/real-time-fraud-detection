import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

# load dataset
data = pd.read_csv("data/creditcard.csv")

X = data[["Amount"]]
y = data["Class"]

# split dataset
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
# train model
model = RandomForestClassifier(n_estimators=100, max_depth=5, class_weight="balanced", random_state=42)

model.fit(X_train, y_train)

# save model
joblib.dump(model, "model/fraud_model.pkl")

print("Model trained and saved")