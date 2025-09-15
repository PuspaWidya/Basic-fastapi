# """Initialize SQLite database"""

# import os
# from pathlib import Path
# from sqlite3 import connect, Connection, Cursor, IntegrityError

# conn: Connection | None = None
# curs: Cursor | None = None

# def get_db(name: str|None = None, reset: bool = False):
#     """Connect to SQLite database file"""
#     global conn, curs
#     if conn:
#         if not reset:
#             return
#         conn = None
#     if not name:
#         name = os.getenv("CRYPTID_SQLITE_DB")
#         top_dir = Path(__file__).resolve().parents[1] # repo top
#         db_dir = top_dir / "db"
#         db_name = "cryptid.db"
#         db_path = str(db_dir / db_name)
#         name = os.getenv("CRYPTID_SQLITE_DB", db_path)
#     conn = connect(name, check_same_thread=False)
#     curs = conn.cursor()

# get_db()

import os
from pathlib import Path
from sqlite3 import connect, Connection, Cursor, IntegrityError

conn: Connection | None = None
curs: Cursor | None = None

def get_db(name: str | None = None, reset: bool = False):
    """Connect to SQLite database file"""
    global conn, curs
    if conn:
        if not reset:
            return  # Already connected
        conn.close()
        conn = None

    # Determine DB path
    if not name:
        # Use environment variable if set
        name = os.getenv("CRYPTID_SQLITE_DB")
        top_dir = Path(__file__).resolve().parents[1]  # repo top
        db_dir = top_dir / "db"
        # db_dir.mkdir(parents=True, exist_ok=True)  # <-- ensure directory exists
        db_name = "cryptid.db"
        db_path = str(db_dir / db_name)
        # Use env var if exists, else default path
        name = name or db_path

    print("Connecting to SQLite DB at:", name)  # helpful for debugging
    conn = connect(name, check_same_thread=False)
    curs = conn.cursor()

    # Create table if it doesn't exist
    curs.execute("""
    CREATE TABLE IF NOT EXISTS creature (
        name TEXT PRIMARY KEY,
        description TEXT,
        country TEXT,
        area TEXT,
        aka TEXT
    )
    """)
    conn.commit()

# Initialize DB at import
get_db()