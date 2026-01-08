import requests
import sqlite3

data = requests.get("http://localhost:8000/books").json()

print(data)

conn = sqlite3.connect('books.db')
cursor = conn.cursor()

query = """
CREATE TABLE IF NOT EXISTS books(
    id INTEGER PRIMARY KEY,
    title TEXT,
    author VARCHAR(100),
    year INTEGER
)
"""

cursor.execute(query)

for book in data:
    cursor.execute(
        "INSERT INTO books (title, author, year) VALUES (?, ?, ?)",
        (book['title'], book['author'], book['year'])
    )


conn.commit()

cursor.execute("SELECT * FROM books")
rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()