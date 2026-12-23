
from flask import Flask, jsonify
from datetime import datetime, timezone

app = Flask(__name__)

APP_NAME = "CloudOps"
APP_VERSION = "1.0.0"


@app.route("/")
def home():
    return jsonify({
        "application": APP_NAME,
        "message": "Welcome to CloudOps!",
        "version": APP_VERSION
    })


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": APP_NAME,
        "timestamp": datetime.now(timezone.utc).isoformat()
    })


@app.route("/version")
def version():
    return jsonify({
        "application": APP_NAME,
        "version": APP_VERSION
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
