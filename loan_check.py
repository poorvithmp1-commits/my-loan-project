import requests

url = "http://127.0.0.1:5000/predict"
data = {"income": 5000, "loan": 2000}

try:
    response = requests.post(url, json=data)
    print("Raw response:", response.text)  # See exactly what server sent
    response_data = response.json()        # Parse JSON
    print("Loan Status:", response_data.get("result", "No result key"))

except requests.exceptions.ConnectionError:
    print("Error: Could not connect to server. Is Flask running?")
except ValueError:
    print("Error: Server did not return valid JSON")
except Exception as e:
    print("An error occurred:", e)
