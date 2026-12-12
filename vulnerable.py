import sqlite3
import os

DB = "users.db"

def setup():
    if os.path.exists(DB):
        os.remove(DB)
    conn = sqlite3.connect(DB)
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE users (username TEXT, password TEXT)")
    cursor.execute("INSERT INTO users VALUES ('admin', 'admin123')")
    cursor.execute("INSERT INTO users VALUES ('timothy', 'pass123')")
    conn.commit()
    conn.close()
    print("Database created with 2 users")

def login(username, password):
    conn = sqlite3.connect(DB)
    cursor = conn.cursor()
    # VULNERABLE: input goes directly into query
    query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
    print(f"Running query: {query}")
    cursor.execute(query)
    result = cursor.fetchone()
    conn.close()
    return result is not None

if __name__ == "__main__":
    setup()
    print("Normal login:", login("admin", "admin123"))
    print("Wrong login:", login("admin", "wrong"))
    print("EXPLOIT login:", login("admin' OR '1'='1", "anything"))
