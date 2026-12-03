
import sqlite3
from pathlib import Path

# Database file location
BASE_DIR = Path(__file__).resolve().parent
DATABASE_DIR = BASE_DIR / "database"
DATABASE_PATH = DATABASE_DIR / "safewatch.db"


# Create database and incidents table
def init_db():
    DATABASE_DIR.mkdir(exist_ok=True)

    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS incidents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            video_name TEXT NOT NULL,
            activity TEXT NOT NULL,
            timestamp TEXT DEFAULT CURRENT_TIMESTAMP,
            alert_status TEXT DEFAULT 'Pending',
            review_status TEXT DEFAULT 'Pending'
        )
    """)

    connection.commit()
    connection.close()

    print("Database initialized successfully!")


# Add a new incident
def add_incident(video_name, activity):
    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO incidents (video_name, activity)
        VALUES (?, ?)
    """, (video_name, activity))

    incident_id = cursor.lastrowid

    connection.commit()
    connection.close()

    return incident_id


# Get all incident records
def get_all_incidents():
    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM incidents ORDER BY id DESC")
    incidents = cursor.fetchall()

    connection.close()

    return incidents


# Update human review status
def update_review_status(incident_id, status):
    if status not in ("Confirmed", "Dismissed"):
        raise ValueError("Invalid review status")

    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE incidents
        SET review_status = ?
        WHERE id = ?
    """, (status, incident_id))

    connection.commit()
    updated = cursor.rowcount
    connection.close()

    return updated > 0


if __name__ == "__main__":
    init_db()
