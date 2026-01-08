import pandas as  pd
import sqlite3

conn = sqlite3.connect('users.db')
cursor = conn.cursor()

user_data = pd.read_csv('users.csv')

query = """
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY,
        name VARCHAR(100),
        email VARCHAR(100)
    )
"""

cursor.execute(query)

for index, row in user_data.iterrows():
    cursor.execute(
        "INSERT INTO users (name, email) VALUES (?, ?)",
        (row['name'], row['email'])
    )
    
conn.commit()

cursor.execute("SELECT * FROM users")
rows = cursor.fetchall()

for row in rows:
    print(row)
    
conn.close()