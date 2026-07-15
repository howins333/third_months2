from db.database import get_db
from db.queries import GET_TOP_USERS

def top_users():
    conn = get_db
    rows = conn.execute(GET_TOP_USERS).fetchall()
    conn.close()
    return rows