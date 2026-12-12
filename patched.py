import sqlite3

# PATCHED - Secure version
def login(username, password):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    # FIX: Parameterized query - input is treated as data, not code
    query = "SELECT * FROM users WHERE username=? AND password=?"
    cursor.execute(query, (username, password))
    result = cursor.fetchone()
    conn.close()
    return result is not None

# Exploit admin' OR '1'='1 now fails - it searches for that literal username
