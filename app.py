from flask import Flask, jsonify
from flask_cors import CORS
from pymongo import MongoClient

app = Flask(__name__)
CORS(app)

# Connect to local MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["interview_db"]
users = db["users"]

@app.route("/")
def home():
    return jsonify({"message": "Flask + MongoDB is working!"})

@app.route("/add-user")
def add_user():
    users.insert_one({"name": "Varsha", "role": "Student"})
    return jsonify({"message": "User added successfully!"})

@app.route("/get-users")
def get_users():
    data = list(users.find({}, {"_id": 0}))
    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=True)
from flask import request, jsonify
import hashlib

# Signup route
@app.route("/signup", methods=["POST"])
def signup():
    data = request.get_json()
    username = data.get("username")
    email = data.get("email")
    password = data.get("password")

    # Hash the password for security
    hashed_pw = hashlib.sha256(password.encode()).hexdigest()

    user = {
        "username": username,
        "email": email,
        "password": hashed_pw
    }

    # Insert into MongoDB
    db.users.insert_one(user)

    return jsonify({"message": "User registered successfully!"})

# Login route
@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")

    hashed_pw = hashlib.sha256(password.encode()).hexdigest()
    user = db.users.find_one({"email": email, "password": hashed_pw})

    if user:
        return jsonify({"message": "Login successful!"})
    else:
        return jsonify({"message": "Invalid credentials"}), 401
