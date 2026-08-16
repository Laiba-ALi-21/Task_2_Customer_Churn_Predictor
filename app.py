from flask import Flask, request, jsonify
import pandas as pd
import joblib

app = Flask(__name__)

# Load the trained customer churn model
model = joblib.load("customer_churn_model.pkl")


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Customer Churn Prediction API is running!"
    })


@app.route("/predict", methods=["POST"])
def predict():

    data = request.get_json()

    # Convert JSON input into a DataFrame
    input_data = pd.DataFrame([data])

    # Make prediction
    prediction = model.predict(input_data)[0]

    # Get probability of churn
    probability = model.predict_proba(input_data)[0][1]

    # Convert prediction to Yes/No
    churn_prediction = "Yes" if prediction == 1 else "No"

    return jsonify({
        "Churn Prediction": churn_prediction,
        "Churn Probability": round(float(probability), 4)
    })


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)