from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json
    credit = int(data["credit"])

    if credit == 1:
        return jsonify({"result": "Loan Approved ✅"})
    else:
        return jsonify({"result": "Loan Rejected ❌"})

if __name__ == "__main__":
    app.run()
