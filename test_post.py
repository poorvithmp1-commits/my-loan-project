import requests

url = "http://127.0.0.1:5000/predict"
data = {"income": 5000, "loan": 2000}

response = requests.post(url, json=data)
print(response.json())
