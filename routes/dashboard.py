from flask import Blueprint, jsonify, g
from utils.decorators import login_required, role_required

dashboard_bp = Blueprint("dashboard", __name__)


# ==========================================
# COMMON DASHBOARD
# ==========================================

@dashboard_bp.route("/", methods=["GET"])
@login_required
def dashboard():

    return jsonify({
        "message": "Welcome to SolarTrade Dashboard",
        "user": g.current_user
    }), 200


# ==========================================
# PROSUMER DASHBOARD
# ==========================================

@dashboard_bp.route("/prosumer", methods=["GET"])
@role_required("prosumer")
def prosumer_dashboard():

    return jsonify({
        "message": "Welcome to Prosumer Dashboard",
        "user": g.current_user,
        "features": [
            "Solar energy generation",
            "Sell surplus energy",
            "Smart meter monitoring",
            "Carbon credits",
            "Wallet management"
        ]
    }), 200


# ==========================================
# CONSUMER DASHBOARD
# ==========================================

@dashboard_bp.route("/consumer", methods=["GET"])
@role_required("consumer")
def consumer_dashboard():

    return jsonify({
        "message": "Welcome to Consumer Dashboard",
        "user": g.current_user,
        "features": [
            "Purchase energy",
            "Energy consumption monitoring",
            "Smart billing",
            "Appliance scheduling",
            "Wallet management"
        ]
    }), 200


# ==========================================
# ADMIN DASHBOARD
# ==========================================

@dashboard_bp.route("/admin", methods=["GET"])
@role_required("admin")
def admin_dashboard():

    return jsonify({
        "message": "Welcome to Admin Dashboard",
        "user": g.current_user,
        "features": [
            "User management",
            "Transaction monitoring",
            "Complaint management",
            "Anomaly detection",
            "System analytics"
        ]
    }), 200


# ==========================================
# AUDITOR DASHBOARD
# ==========================================

@dashboard_bp.route("/auditor", methods=["GET"])
@role_required("auditor")
def auditor_dashboard():

    return jsonify({
        "message": "Welcome to Auditor Dashboard",
        "user": g.current_user,
        "features": [
            "Transaction auditing",
            "Audit logs",
            "Carbon credit verification",
            "Compliance reports"
        ]
    }), 200