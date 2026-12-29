"""Import name and email columns from CSV into a SQLite database."""

import argparse
import csv
import sqlite3
from pathlib import Path


def import_users(csv_file: Path, database: Path) -> int:
    if not csv_file.is_file():
        raise FileNotFoundError(f"CSV file not found: {csv_file}")

    with sqlite3.connect(database) as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                email TEXT NOT NULL
            )
            """
        )
        connection.execute("DELETE FROM users")

        count = 0
        with csv_file.open("r", newline="", encoding="utf-8-sig") as source:
            reader = csv.DictReader(source)
            required = {"name", "email"}
            if reader.fieldnames is None:
                raise ValueError("CSV must contain name and email columns")

            normalized_fields = {
                field.strip().lower(): field for field in reader.fieldnames if field
            }
            if not required.issubset(normalized_fields):
                raise ValueError("CSV must contain name and email columns")

            for row in reader:
                name = (row.get(normalized_fields["name"]) or "").strip()
                email = (row.get(normalized_fields["email"]) or "").strip()
                if name and email:
                    connection.execute(
                        "INSERT INTO users (name, email) VALUES (?, ?)",
                        (name, email),
                    )
                    count += 1
        return count


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, default=Path(__file__).with_name("users.csv"))
    parser.add_argument(
        "--database", type=Path, default=Path(__file__).with_name("users.db")
    )
    args = parser.parse_args()

    count = import_users(args.csv, args.database)
    print(f"Imported {count} users into {args.database}")
    with sqlite3.connect(args.database) as connection:
        for row in connection.execute("SELECT id, name, email FROM users ORDER BY id"):
            print(row)


if __name__ == "__main__":
    main()
