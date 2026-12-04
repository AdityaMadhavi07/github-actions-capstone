# Flask application aur JSON response utility import karta hai.
from flask import Flask, jsonify

# Flask application instance create karta hai.
app = Flask(__name__)


# Root endpoint define karta hai.
@app.get("/")
def home():
    # Application information ke saath HTTP 200 response return karta hai.
    return jsonify(message="Day 48 CI/CD pipeline is working"), 200


# Pipeline aur monitoring ke liye health endpoint define karta hai.
@app.get("/health")
def health():
    # Healthy application status return karta hai.
    return jsonify(status="UP"), 200


# File directly execute hone par development server start karta hai.
if __name__ == "__main__":
    # All interfaces par port 5000 listen karta hai.
    app.run(host="0.0.0.0", port=5000)