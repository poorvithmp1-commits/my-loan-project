import sqlite3
import os

print("✅ init_db.py started")
print("📂 Current directory:", os.getcwd())

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS loan_applications (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    income INTEGER,
    loan_amount INTEGER,
    credit_history INTEGER,
    result TEXT
)
""")

conn.commit()
conn.close()

print("✅ Database and table created successfully")

