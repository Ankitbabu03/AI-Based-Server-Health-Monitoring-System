from sklearn.ensemble import IsolationForest
import numpy as np

# Sample training data
training_data = np.array([
    [20, 30, 40],
    [25, 35, 45],
    [22, 33, 44],
    [80, 90, 95]  # abnormal data
])

# Train Isolation Forest model
model = IsolationForest(contamination=0.1)

model.fit(training_data)

# New server metrics
new_data = np.array([[85, 92, 97]])

# Predict anomaly
prediction = model.predict(new_data)

if prediction[0] == -1:
    print("Anomaly Detected!")
else:
    print("System Normal")