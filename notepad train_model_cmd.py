import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier

print("🔹 Loading dataset...")
df = pd.read_csv("loan_data.csv")

X = df.drop("Loan_Status", axis=1)
y = df["Loan_Status"]

print("🔹 Scaling data...")
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

print("🔹 Training model...")
model = RandomForestClassifier(random_state=42)
model.fit(X_scaled, y)

print("🔹 Saving model...")
pickle.dump(model, open("model.pkl", "wb"))
pickle.dump(scaler, open("scaler.pkl", "wb"))

print("✅ model.pkl and scaler.pkl created successfully")
