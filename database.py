from pymongo import MongoClient

# MongoDB Atlas Connection
client = MongoClient("mongodb+srv://admin:admin123@serverhealthcluster.jgfy6ga.mongodb.net/?retryWrites=true&w=majority&appName=ServerHealthCluster")

# Create Database
db = client["server_health_db"]

# Create Collection
collection = db["metrics"]

# Sample Monitoring Data
sample_data = {
    "cpu_usage": 45,
    "ram_usage": 60,
    "disk_usage": 70
}

# Insert Data into MongoDB
collection.insert_one(sample_data)

print("Data inserted successfully!")