import requests

url = "https://openlibrary.org/search.json"

para = {
    "q" : "python",
    "limit" : 20,
    "fields" : "title,author_name,first_publish_year"
}

response = requests.get(url, params=para,timeout=10)

response.raise_for_status()

data = response.json()

books = data.get("docs", [])

for book in books:
    title = book.get("title")
    author = book.get("author_name", ["Unknown"])[0]
    year = book.get("first_publish_year", "Unknown")
    
    print(f"Title: {title}, Author: {author}, Year: {year}")

import sqlite3 

conn = sqlite3.connect("books.db")
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY,
        title TEXT,
        author TEXT,
        year INTEGER
    )
""")

for book in books:
    title = book.get("title")
    author = book.get("author_name", ["Unknown"])[0]
    year = book.get("first_publish_year", "Unknown")
    
    cursor.execute("""
        INSERT INTO books (title, author, year) VALUES (?, ?, ?)
    """, (title, author, year))

conn.commit()

cursor.execute("SELECT * FROM books")

results = cursor.fetchall() 

for row in results:
    print(f"ID: {row[0]}, Title: {row[1]}, Author: {row[2]}, Year: {row[3]}")   