"""
database.py
Handles local SQLite database operations for historical weight and BMI tracking.
"""
import sqlite3
import os

DB_NAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bmi_tracker.db")

def get_connection():
    return sqlite3.connect(DB_NAME)

def initialize_db():
    """Creates the necessary tables if they do not exist."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS bmi_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            weight REAL NOT NULL,
            height REAL NOT NULL,
            unit_system TEXT NOT NULL,
            bmi REAL NOT NULL,
            category TEXT NOT NULL,
            gender TEXT NOT NULL,
            age INTEGER NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def add_log(date_str: str, weight: float, height: float, unit_system: str, bmi: float, category: str, gender: str, age: int):
    """Inserts a new calculation log into the database."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO bmi_logs (date, weight, height, unit_system, bmi, category, gender, age)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (date_str, weight, height, unit_system, bmi, category, gender, age))
    conn.commit()
    conn.close()

def get_all_logs() -> list[dict]:
    """Retrieves all logs ordered by date ascending."""
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM bmi_logs ORDER BY date ASC, id ASC")
    rows = cursor.fetchall()
    
    logs = []
    for r in rows:
        logs.append({
            "id": r["id"],
            "date": r["date"],
            "weight": r["weight"],
            "height": r["height"],
            "unit_system": r["unit_system"],
            "bmi": r["bmi"],
            "category": r["category"],
            "gender": r["gender"],
            "age": r["age"]
        })
    conn.close()
    return logs

def delete_log(log_id: int):
    """Deletes a log by its unique ID."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM bmi_logs WHERE id = ?", (log_id,))
    conn.commit()
    conn.close()

def clear_all_logs():
    """Deletes all logged records."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM bmi_logs")
    conn.commit()
    conn.close()
