
"""Persistent local memory manager for JARVIS."""

import sqlite3
from pathlib import Path


class MemoryManager:
    def __init__(self, database_path=None):
        if database_path is None:
            database_path = (
                Path(__file__).resolve().parent.parent
                / "data"
                / "jarvis_memory.db"
            )

        self.database_path = Path(database_path)
        self.database_path.parent.mkdir(
            parents=True, exist_ok=True
        )

        self._initialize_database()

    def _connect(self):
        return sqlite3.connect(self.database_path)

    def _initialize_database(self):
        with self._connect() as connection:
            connection.execute("""
                CREATE TABLE IF NOT EXISTS memories (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    content TEXT NOT NULL,
                    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
                )
            """)

    def save(self, content):
        content = content.strip()

        if not content:
            raise ValueError("Memory cannot be empty.")

        with self._connect() as connection:
            cursor = connection.execute(
                "INSERT INTO memories (content) VALUES (?)",
                (content,)
            )
            return cursor.lastrowid

    def get_all(self):
        with self._connect() as connection:
            return connection.execute("""
                SELECT id, content, created_at
                FROM memories
                ORDER BY id DESC
            """).fetchall()

    def delete(self, memory_id):
        with self._connect() as connection:
            cursor = connection.execute(
                "DELETE FROM memories WHERE id = ?",
                (memory_id,)
            )
            return cursor.rowcount > 0

    def clear(self):
        with self._connect() as connection:
            cursor = connection.execute(
                "DELETE FROM memories"
            )
            return cursor.rowcount
