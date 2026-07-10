import sqlite3

def create_database():

    conn = sqlite3.connect("resume.db")

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS candidates(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            name TEXT,

            email TEXT,

            phone TEXT,

            skills TEXT,

            education TEXT,

            experience TEXT,

            score REAL,

            status TEXT,

            suggestion TEXT,

            resume TEXT

        )
    """)

    conn.commit()

    conn.close()


create_database()