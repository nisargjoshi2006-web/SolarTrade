from flask import Blueprint, request, jsonify, current_app, session
from werkzeug.security import generate_password_hash, check_password_hash
from database import get_db_connection
import mysql.connector

auth_bp = Blueprint("auth", __name__)


# ==========================================
# USER REGISTRATION API
# ==========================================

@auth_bp.route("/register", methods=["POST"])
def register():

    data = request.get_json(silent=True) or {}

    full_name = str(data.get("full_name", "")).strip()
    email = str(data.get("email", "")).strip().lower()
    password = data.get("password", "")
    phone = data.get("phone", "")
    role = data.get("role", "consumer")
    address = data.get("address", "")

    if not full_name or not email or not password:
        return jsonify({
            "message": "Name, email and password are required"
        }), 400

    if not isinstance(password, str) or len(password) < 8:
        return jsonify({
            "message": "Password must contain at least 8 characters"
        }), 400

    if role not in ["prosumer", "consumer"]:
        return jsonify({
            "message": "Invalid registration role"
        }), 400

    connection = None
    cursor = None

    try:

        connection = get_db_connection()

        if connection is None:
            return jsonify({
                "message": "Database connection failed"
            }), 500

        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            "SELECT user_id FROM users WHERE email = %s",
            (email,)
        )

        existing_user = cursor.fetchone()

        if existing_user:
            return jsonify({
                "message": "Email already registered"
            }), 409

        password_hash = generate_password_hash(password)

        cursor.execute(
            """
            INSERT INTO users
            (full_name, email, password_hash, phone, role, address)
            VALUES (%s, %s, %s, %s, %s, %s)
            """,
            (
                full_name,
                email,
                password_hash,
                phone,
                role,
                address
            )
        )

        user_id = cursor.lastrowid

        # Automatically create a virtual wallet
        cursor.execute(
            """
            INSERT INTO wallets (user_id, balance)
            VALUES (%s, %s)
            """,
            (user_id, 0.00)
        )

        connection.commit()

        return jsonify({
            "message": "Registration successful",
            "user_id": user_id,
            "role": role,
            "wallet_balance": 0.00
        }), 201

    except mysql.connector.IntegrityError as error:

        if connection is not None:
            connection.rollback()

        if error.errno == 1062:
            return jsonify({
                "message": "Email already registered"
            }), 409

        current_app.logger.exception("Registration failed")

        return jsonify({
            "message": "Registration failed"
        }), 500

    except Exception:

        if connection is not None:
            connection.rollback()

        current_app.logger.exception("Registration failed")

        return jsonify({
            "message": "Registration failed"
        }), 500

    finally:

        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()


# ==========================================
# USER LOGIN API WITH SESSION MANAGEMENT
# ==========================================

@auth_bp.route("/login", methods=["POST"])
def login():

    data = request.get_json(silent=True) or {}

    email = str(data.get("email", "")).strip().lower()
    password = data.get("password", "")

    if not email or not isinstance(password, str) or not password:
        return jsonify({
            "message": "Email and password are required"
        }), 400

    connection = None
    cursor = None

    try:

        connection = get_db_connection()

        if connection is None:
            return jsonify({
                "message": "Database connection failed"
            }), 500

        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            """
            SELECT user_id, full_name, email,
                   password_hash, role, status
            FROM users
            WHERE email = %s
            """,
            (email,)
        )

        user = cursor.fetchone()

        if (
            not user
            or user["status"] != "active"
            or not check_password_hash(
                user["password_hash"], password
            )
        ):
            return jsonify({
                "message": "Invalid credentials or inactive account"
            }), 401

        # Create a secure login session
        session.clear()
        session.permanent = True
        session["user_id"] = user["user_id"]

        return jsonify({
            "message": "Login successful",
            "user_id": user["user_id"],
            "full_name": user["full_name"],
            "email": user["email"],
            "role": user["role"]
        }), 200

    except Exception:

        current_app.logger.exception("Login failed")

        return jsonify({
            "message": "Login failed"
        }), 500

    finally:

        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()
            # ==========================================
# CURRENT USER PROFILE API
# ==========================================

@auth_bp.route("/me", methods=["GET"])
def get_profile():

    user_id = session.get("user_id")

    if not user_id:
        return jsonify({
            "message": "Please log in first"
        }), 401

    connection = None
    cursor = None

    try:
        connection = get_db_connection()

        if connection is None:
            return jsonify({
                "message": "Database connection failed"
            }), 500

        cursor = connection.cursor(dictionary=True)

        cursor.execute("""
            SELECT u.user_id, u.full_name, u.email,
                   u.role, u.phone, u.address,
                   u.status, w.balance
            FROM users u
            LEFT JOIN wallets w
            ON u.user_id = w.user_id
            WHERE u.user_id = %s
        """, (user_id,))

        user = cursor.fetchone()

        if not user or user["status"] != "active":
            session.clear()

            return jsonify({
                "message": "Account unavailable"
            }), 401

        return jsonify({
            "message": "Profile retrieved successfully",
            "user": user
        }), 200

    except Exception:

        current_app.logger.exception("Profile retrieval failed")

        return jsonify({
            "message": "Unable to retrieve profile"
        }), 500

    finally:

        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()


# ==========================================
# USER LOGOUT API
# ==========================================

@auth_bp.route("/logout", methods=["POST"])
def logout():

    session.clear()

    return jsonify({
        "message": "Logout successful"
    }), 200
    