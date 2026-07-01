import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

# Users table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password_hash BLOB
)
""")

# Password vault table
cursor.execute("""
CREATE TABLE IF NOT EXISTS credentials(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    website TEXT,
    account_username TEXT,
    encrypted_password BLOB
)
""")

conn.commit()
conn.close()

print("Database created successfully!")