"""Fetch books from the Open Library REST API and store them in SQLite."""

import argparse
import sqlite3
from pathlib import Path

import requests

API_URL = "https://openlibrary.org/search.json"


def fetch_books(query: str = "python", limit: int = 20) -> list[dict]:
    response = requests.get(
        API_URL,
        params={"q": query, "limit": limit, "fields": "title,author_name,first_publish_year"},
        timeout=10,
    )
    response.raise_for_status()
    return response.json().get("docs", [])


def normalize_books(records: list[dict]) -> list[tuple[str, str, int | None]]:
    books = []
    for record in records:
        title = record.get("title") or "Unknown"
        authors = record.get("author_name") or ["Unknown"]
        year = record.get("first_publish_year")
        books.append((title, authors[0], year if isinstance(year, int) else None))
    return books


def store_books(database: Path, books: list[tuple[str, str, int | None]]) -> None:
    with sqlite3.connect(database) as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                year INTEGER
            )
            """
        )
        connection.execute("DELETE FROM books")
        connection.executemany(
            "INSERT INTO books (title, author, year) VALUES (?, ?, ?)", books
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--query", default="python")
    parser.add_argument("--limit", type=int, default=20)
    parser.add_argument("--database", type=Path, default=Path(__file__).with_name("books.db"))
    args = parser.parse_args()

    books = normalize_books(fetch_books(args.query, args.limit))
    store_books(args.database, books)

    print(f"Stored {len(books)} books in {args.database}")
    with sqlite3.connect(args.database) as connection:
        for row in connection.execute(
            "SELECT id, title, author, year FROM books ORDER BY id"
        ):
            print(row)


if __name__ == "__main__":
    main()
