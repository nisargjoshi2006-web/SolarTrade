"""SolarTrade - first Flask application.

This file is the backend entry point. Running it starts a local web server
that can answer the homepage and a simple health check.
"""

from flask import Flask, jsonify

# Create the Flask application object. __name__ tells Flask where this file lives
# so it can find related files (templates, static files) later.
app = Flask(__name__)


@app.route("/")
def home():
    """Homepage. A browser visit to http://127.0.0.1:5000/ shows this text."""
    return "Welcome to SolarTrade"


@app.route("/api/health")
def health():
    """Health check. Returns JSON so other programs can confirm the server is up."""
    return jsonify(
        {
            "status": "ok",
            "service": "SolarTrade",
            "message": "Backend is running",
        }
    )


# This block runs only when you start the file directly (python app.py).
# It does not run if another file imports app.
if __name__ == "__main__":
    # debug=True reloads the server when you save this file and shows errors
    # in the browser. Use it only while learning on your own computer.
    app.run(debug=True)
