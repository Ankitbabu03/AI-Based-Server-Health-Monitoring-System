from flask import Flask, jsonify
from monitor import get_metrics
from pymongo import MongoClient
from sklearn.ensemble import IsolationForest
import numpy as np

app = Flask(__name__)

# MongoDB Connection
client = MongoClient("mongodb+srv://admin:admin123@serverhealthcluster.jgfy6ga.mongodb.net/?retryWrites=true&w=majority&appName=ServerHealthCluster")

db = client["server_health_db"]
collection = db["metrics"]

# AI Model Training Data
training_data = np.array([
    [20, 30, 40],
    [25, 35, 45],
    [22, 33, 44],
    [80, 90, 95]
])

# Train Isolation Forest Model
model = IsolationForest(contamination=0.1)
model.fit(training_data)

@app.route('/')
def home():
    return "AI-Based Server Health Monitoring System Running"

@app.route('/metrics')
def metrics():

    # Get Live Metrics
    data = get_metrics()

    # Convert to AI Input
    ai_input = np.array([[
        data["cpu_usage"],
        data["ram_usage"],
        data["disk_usage"]
    ]])

    # Predict Anomaly
    prediction = model.predict(ai_input)

    if prediction[0] == -1:
        status = "Anomaly Detected"
    else:
        status = "System Normal"

    # Store in MongoDB
    save_data = {
        "cpu_usage": data["cpu_usage"],
        "ram_usage": data["ram_usage"],
        "disk_usage": data["disk_usage"],
        "status": status
    }

    result = collection.insert_one(save_data)

    # Return API Response
    save_data["_id"] = str(result.inserted_id)
    return jsonify(save_data)

if __name__ == '__main__':
    app.run(debug=True)