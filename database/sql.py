import sqlite3

conn = sqlite3.connect("my_database.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    price REAL,
    availability TEXT,
    rating TEXT,
    link TEXT
)
""")

cursor.execute("INSERT INTO books (title, price, availability, rating, link) VALUES (?, ?, ?, ?, ?)",
               ("Harry Potter", 10.50, "In stock", "Five", "https://example.com"))

cursor.execute("SELECT * FROM books")
print(cursor.fetchall())

conn.commit()
conn.close()


import sqlite3
import pandas as pd

conn = sqlite3.connect("my_database.db")

df = pd.read_sql("SELECT * FROM books", conn)

df.to_csv("books_from_db.csv", index=False, encoding="utf-8")

conn.close()

print("CSV file created successfully: books_from_db.csv")
