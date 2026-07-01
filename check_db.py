import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM credentials")
rows = cursor.fetchall()

print("Rows found:", len(rows))

for row in rows:
    print(row)

conn.close()