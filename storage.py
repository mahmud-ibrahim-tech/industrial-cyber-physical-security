import json
import os
import sqlite3
from pathlib import Path
from contextlib import contextmanager

DB = Path(os.environ.get("INDUSTRIAL_DB", Path(__file__).parent / "data" / "events.db"))

@contextmanager
def connection(path=DB):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path)
    try:
        conn.execute("CREATE TABLE IF NOT EXISTS events (id INTEGER PRIMARY KEY, payload TEXT NOT NULL)")
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()

def save(event, path=DB):
    with connection(path) as con:
        con.execute("INSERT INTO events(payload) VALUES (?)", (json.dumps(event),))

def list_events(limit=1000, path=DB):
    with connection(path) as con:
        rows = con.execute("SELECT id, payload FROM events ORDER BY id DESC LIMIT ?", (max(1, min(int(limit), 5000)),)).fetchall()
    return [{"id": i, **json.loads(payload)} for i, payload in reversed(rows)]

def reset(path=DB):
    with connection(path) as con:
        con.execute("DELETE FROM events")
