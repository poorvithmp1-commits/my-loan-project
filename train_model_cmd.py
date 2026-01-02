import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
import pickle
import sys

print("Loading dataset...", flush=True)
df = pd.read_csv("loan_data.csv")

print("Scaling data...", flush=True)
X = df[["Income", "LoanAmount", "CreditScore"]]
y = df["Loan_Status"].map({"Y": 1, "N": 0})

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

print("Training model...", flush=True)
model = RandomForestClassifier()
model.fit(X_scaled, y)

print("Saving model...", flush=True)
pickle.dump(model, open("model.pkl", "wb"))
pickle.dump(scaler, open("scaler.pkl", "wb"))

print("model.pkl and scaler.pkl created successfully", flush=True)
