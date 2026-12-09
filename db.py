import psycopg
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

def get_connection():
    return psycopg.connect(DATABASE_URL)


def get_all_notes():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM notes")
            return cur.fetchall()


def get_note_by_id(note_id: int):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT * FROM notes WHERE id = %s",
                (note_id,)
            )
            return cur.fetchone()


def create_note(title: str, content: str):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO notes (title, content)
                VALUES (%s, %s)
                RETURNING id, title, content
                """,
                (title, content)
            )
            return cur.fetchone()

def note_exists(note_id : int):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT EXISTS(SELECT 1 FROM notes WHERE id = %s)",
                (note_id,)
            )
            return cur.fetchone()[0]
def delete_note(note_id : int):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "DELETE FROM notes WHERE id = %s RETURNING id",
                (note_id,)
            )
            return cur.fetchone() is not None
if __name__ == "__main__":
    with get_connection() as conn:
        print("Successfully connected to PostgreSQL!")