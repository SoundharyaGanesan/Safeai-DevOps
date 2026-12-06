"""Minimal Flask service with health and welcome endpoints."""

from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/health")
def health():
    """Report that the service is running."""
    return jsonify(status="healthy")


@app.get("/")
def welcome():
    """Return a welcome message."""
    return jsonify(message="Welcome to the Flask service!")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
