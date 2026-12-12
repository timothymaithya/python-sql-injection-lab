import sqlite3

# VULNERABLE - DO NOT USE IN PRODUCTION
def login(username, password):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    # VULNERABLE: user input directly in query
    query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
    cursor.execute(query)
    result = cursor.fetchone()
    conn.close()
    return result is not None

# Exploit: username = admin' OR '1'='1
# This bypasses login because '1'='1' is always true
