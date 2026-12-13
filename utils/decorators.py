from functools import wraps
from flask import session, jsonify, g, current_app
from database import get_db_connection


# ==========================================
# LOGIN REQUIRED DECORATOR
# ==========================================

def login_required(func):

    @wraps(func)
    def wrapper(*args, **kwargs):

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
                SELECT user_id, full_name, email, role, status
                FROM users
                WHERE user_id = %s
            """, (user_id,))

            user = cursor.fetchone()

            if not user or user["status"] != "active":
                session.clear()

                return jsonify({
                    "message": "Account unavailable"
                }), 401

            g.current_user = user

        except Exception:

            current_app.logger.exception(
                "Authentication failed"
            )

            return jsonify({
                "message": "Authentication failed"
            }), 500

        finally:

            if cursor is not None:
                cursor.close()

            if connection is not None:
                connection.close()

        return func(*args, **kwargs)

    return wrapper


# ==========================================
# ROLE REQUIRED DECORATOR
# ==========================================

def role_required(*allowed_roles):

    def decorator(func):

        @wraps(func)
        @login_required
        def wrapper(*args, **kwargs):

            user = g.current_user

            if user["role"] not in allowed_roles:

                return jsonify({
                    "message": "Access denied",
                    "required_roles": list(allowed_roles),
                    "your_role": user["role"]
                }), 403

            return func(*args, **kwargs)

        return wrapper

    return decorator