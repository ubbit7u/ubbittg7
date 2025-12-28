from sqlite3 import Connection
from xml.dom.expatbuilder import TEXT_NODE
from datetime import datetime
from db import get_connection

def create_tables():
    conn=get_connection()
    cur=conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS requests(
        id INTEGER PRIMARY KEY AUTOINCREMENT, 
        user_id INTEGER NOT NULL, 
        action TEXT,
        name TEXT,
        phone TEXT,
        comment TEXT,
        photo_id Text,
        created_at TEXT
    );
    """)
    conn.commit()
    conn.close()


def add_request(user_id, name, phone, comment, photo_id, action, created_at):
    conn=get_connection()
    cur=conn.cursor()
    created_at=datetime.now().strftime("%Y-%m-%d %H:%M")
    cur.execute(
        """INSERT INTO requests(user_id, name, phone, comment, photo_id, action, created_at)
        VALUES(?,?,?,?,?,?,?)
        """,
        (user_id, name, phone, comment, photo_id, action, created_at))

    conn.commit()
    conn.close()


def get_request(limits=10):
    conn=get_connection()
    cur=conn.cursor()

    cur.execute("""
        SELECT user_id, name, phone, comment, photo_id, action, created_at
        FROM requests
        ORDER BY created_at DESC
        LIMIT ?
    """, (limits,))

    rows = cur.fetchall()
    conn.close()
    return rows

