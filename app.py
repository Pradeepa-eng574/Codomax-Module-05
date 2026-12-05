from flask import Flask, request, jsonify
import sqlite3
import os
from functools import wraps

app = Flask(__name__)

DATABASE = "students.db"

# API key should be stored as an environment variable
API_KEY = os.environ.get("API_KEY")


def require_api_key(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        if not API_KEY:
            return jsonify({"error": "API key is not configured"}), 500

        key = request.headers.get("X-API-Key")

        if key != API_KEY:
            return jsonify({"error": "Unauthorized access"}), 401

        return func(*args, **kwargs)

    return wrapper


def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def create_table():
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


@app.route("/")
def home():
    return "Welcome to Student Management API!"


@app.route("/students", methods=["POST"])
@require_api_key
def add_student():
    data = request.get_json(silent=True)

    if not data:
        return jsonify({"error": "JSON data is required"}), 400

    name = data.get("name")
    email = data.get("email")

    if not isinstance(name, str) or not name.strip():
        return jsonify({"error": "Valid name is required"}), 400

    if not isinstance(email, str) or "@" not in email:
        return jsonify({"error": "Valid email is required"}), 400

    conn = get_db_connection()

    conn.execute(
        "INSERT INTO students (name, email) VALUES (?, ?)",
        (name.strip(), email.strip())
    )

    conn.commit()
    conn.close()

    return jsonify({"message": "Student added successfully!"}), 201


@app.route("/students", methods=["GET"])
@require_api_key
def get_students():
    conn = get_db_connection()
    students = conn.execute("SELECT * FROM students").fetchall()
    conn.close()

    return jsonify([dict(student) for student in students])


@app.route("/students/<int:student_id>", methods=["PUT"])
@require_api_key
def update_student(student_id):
    data = request.get_json(silent=True)

    if not data:
        return jsonify({"error": "JSON data is required"}), 400

    name = data.get("name")
    email = data.get("email")

    if not isinstance(name, str) or not name.strip():
        return jsonify({"error": "Valid name is required"}), 400

    if not isinstance(email, str) or "@" not in email:
        return jsonify({"error": "Valid email is required"}), 400

    conn = get_db_connection()

    cursor = conn.execute(
        "UPDATE students SET name = ?, email = ? WHERE id = ?",
        (name.strip(), email.strip(), student_id)
    )

    conn.commit()
    conn.close()

    if cursor.rowcount == 0:
        return jsonify({"error": "Student not found"}), 404

    return jsonify({"message": "Student updated successfully!"})


@app.route("/students/<int:student_id>", methods=["DELETE"])
@require_api_key
def delete_student(student_id):
    conn = get_db_connection()

    cursor = conn.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    conn.commit()
    conn.close()

    if cursor.rowcount == 0:
        return jsonify({"error": "Student not found"}), 404

    return jsonify({"message": "Student deleted successfully!"})


if __name__ == "__main__":
    create_table()
    app.run(debug=True)
