import os
from datetime import timedelta
from dotenv import load_dotenv
from flask import session, redirect, render_template, jsonify, Flask
from routes.auth import auth_bp
from routes.dashboard import dashboard_bp

load_dotenv()

app = Flask(__name__)

# Session configuration
app.secret_key = os.environ["SECRET_KEY"]

app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
app.config["PERMANENT_SESSION_LIFETIME"] = timedelta(hours=2)

# Register Blueprints
app.register_blueprint(auth_bp, url_prefix="/api/auth")

app.register_blueprint(
    dashboard_bp,
    url_prefix="/api/dashboard"
)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/health")
def health():

    return jsonify({
        "status": "ok",
        "service": "SolarTrade",
        "message": "Backend is running"
    })
@app.route("/login")
def login_page():
    return render_template("login.html")
@app.route("/register")
def register_page():
    return render_template("register.html")
@app.route("/dashboard")
def dashboard_page():

    if "user_id" not in session:
        return redirect("/login")

    return render_template("dashboard.html")    
if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5001,
        debug=True
    )