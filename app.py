import sqlite3
import os
from functools import wraps
from flask import Flask, request, jsonify

app = Flask(__name__)

API_KEY = os.environ.get("API_KEY", "student-demo-key")


def require_api_key(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        key = request.headers.get("X-API-Key")

        if key != API_KEY:
            return jsonify({"error": "Unauthorized"}), 401

        return func(*args, **kwargs)
    return wrapper


def get_db_connection():
    conn = sqlite3.connect("students.db")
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


create_table()


@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to Student Management API!"
    })


@app.route("/students", methods=["POST"])
@require_api_key
def add_student():
    data = request.get_json(silent=True)

    if not data or not data.get("name") or not data.get("email"):
        return jsonify({"error": "Name and email are required"}), 400

    conn = get_db_connection()
    cursor = conn.execute(
        "INSERT INTO students (name, email) VALUES (?, ?)",
        (data["name"], data["email"])
    )

    student_id = cursor.lastrowid
    conn.commit()
    conn.close()

    return jsonify({
        "message": "Student added successfully",
        "id": student_id
    }), 201


@app.route("/students", methods=["GET"])
@require_api_key
def view_students():
    conn = get_db_connection()
    students = conn.execute(
        "SELECT * FROM students"
    ).fetchall()
    conn.close()

    return jsonify([
        dict(student) for student in students
    ])


@app.route("/students/<int:student_id>", methods=["PUT"])
@require_api_key
def update_student(student_id):
    data = request.get_json(silent=True)

    if not data or not data.get("name") or not data.get("email"):
        return jsonify({"error": "Name and email are required"}), 400

    conn = get_db_connection()
    cursor = conn.execute(
        "UPDATE students SET name=?, email=? WHERE id=?",
        (data["name"], data["email"], student_id)
    )

    updated = cursor.rowcount
    conn.commit()
    conn.close()

    if updated == 0:
        return jsonify({"error": "Student not found"}), 404

    return jsonify({"message": "Student updated successfully"})


@app.route("/students/<int:student_id>", methods=["DELETE"])
@require_api_key
def delete_student(student_id):
    conn = get_db_connection()
    cursor = conn.execute(
        "DELETE FROM students WHERE id=?",
        (student_id,)
    )

    deleted = cursor.rowcount
    conn.commit()
    conn.close()

    if deleted == 0:
        return jsonify({"error": "Student not found"}), 404

    return jsonify({"message": "Student deleted successfully"})


if __name__ == "__main__":
    app.run(debug=True)
