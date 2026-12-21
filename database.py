import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "eventhub.db"


def get_db_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def init_db():
    connection = get_db_connection()

    try:
        with open(BASE_DIR / "schema.sql", encoding="utf-8") as file:
            connection.executescript(file.read())

        connection.commit()
    finally:
        connection.close()


if __name__ == "__main__":
    init_db()
    print("Database initialized successfully.")