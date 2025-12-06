import sqlite3

conn = sqlite3.connect("sync_mappings.db", check_same_thread=False)
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS mappings (
    airtable_id TEXT PRIMARY KEY,
    trello_id TEXT NOT NULL
)
""")
conn.commit()

def get_mapping(airtable_id):
    row = cur.execute(
        "SELECT trello_id FROM mappings WHERE airtable_id=?",
        (airtable_id,)
    ).fetchone()
    return row[0] if row else None

def add_mapping(airtable_id, trello_id):
    cur.execute(
        "INSERT OR REPLACE INTO mappings (airtable_id, trello_id) VALUES (?, ?)",
        (airtable_id, trello_id)
    )
    conn.commit()
