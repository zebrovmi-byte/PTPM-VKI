from __future__ import annotations
import sqlite3
from typing import Any

class TriangleDatabase:
    def __init__(self, connection: sqlite3.Connection | str | None = None):
        self.connection = connection if isinstance(connection, sqlite3.Connection) else sqlite3.connect(connection or ":memory:")
        self.connection.row_factory = sqlite3.Row
        self.connection.execute("""CREATE TABLE IF NOT EXISTS triangles (
            side1 REAL NOT NULL, side2 REAL NOT NULL, side3 REAL NOT NULL,
            triangle_type TEXT, error TEXT,
            PRIMARY KEY (side1, side2, side3))""")
        self.connection.commit()

    @staticmethod
    def _key(sides: tuple[Any, Any, Any]) -> tuple[float, float, float]:
        return tuple(float(value) for value in sides)

    def add(self, sides: tuple[Any, Any, Any], result: dict) -> None:
        self.connection.execute("INSERT OR REPLACE INTO triangles VALUES (?, ?, ?, ?, ?)", (*self._key(sides), result["type"], result["error"]))
        self.connection.commit()

    def get(self, sides: tuple[Any, Any, Any]) -> dict | None:
        row = self.connection.execute("SELECT triangle_type, error FROM triangles WHERE side1=? AND side2=? AND side3=?", self._key(sides)).fetchone()
        return None if row is None else {"type": row["triangle_type"], "error": row["error"]}

    def delete(self, sides: tuple[Any, Any, Any]) -> None:
        self.connection.execute("DELETE FROM triangles WHERE side1=? AND side2=? AND side3=?", self._key(sides))
        self.connection.commit()

    def close(self) -> None:
        self.connection.close()

