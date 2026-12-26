import sqlite3
from datetime import datetime

DB_NAME = "attendance.db"


def create_database():

    with sqlite3.connect(DB_NAME) as conn:

        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS attendance (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                name TEXT NOT NULL,
                date TEXT NOT NULL,
                time TEXT NOT NULL,
                status TEXT DEFAULT 'Present',
                UNIQUE(user_id, date)
            )
        """)

        conn.commit()


def save_attendance(user_id, name):

    now = datetime.now()

    date = now.strftime("%Y-%m-%d")
    time = now.strftime("%H:%M:%S")

    with sqlite3.connect(DB_NAME) as conn:

        cursor = conn.cursor()

        cursor.execute("""
            INSERT OR IGNORE INTO attendance
            (user_id, name, date, time, status)
            VALUES (?, ?, ?, ?, ?)
        """, (user_id, name, date, time, "Present"))

        conn.commit()


def get_attendance():

    with sqlite3.connect(DB_NAME) as conn:

        cursor = conn.cursor()

        cursor.execute("""
            SELECT * FROM attendance
            ORDER BY date DESC, time DESC
        """)

        return cursor.fetchall()


if __name__ == "__main__":

    create_database()

    print("Database Created Successfully!")