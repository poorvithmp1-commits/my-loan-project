import pandas as pd
import os

print("Current folder:", os.getcwd())
print("Files here:", os.listdir())

df = pd.read_csv("loan_data.csv")

print(df.head())
print("Shape:", df.shape)

