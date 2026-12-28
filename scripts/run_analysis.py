#!/usr/bin/env python3
"""Load the generated CSV into in-memory SQLite and run analysis.sql."""

import argparse
import csv
import sqlite3
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, default=ROOT / "data" / "returns.csv")
    parser.add_argument("--sql", type=Path, default=ROOT / "analysis.sql")
    args = parser.parse_args()

    connection = sqlite3.connect(":memory:")
    connection.execute(
        """CREATE TABLE return_items (
            item_id TEXT PRIMARY KEY,
            purchase_date TEXT NOT NULL,
            region TEXT NOT NULL,
            category TEXT NOT NULL,
            item_price REAL NOT NULL,
            returned INTEGER NOT NULL,
            return_date TEXT,
            return_reason TEXT
        )"""
    )

    with args.csv.open(newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        connection.executemany(
            """INSERT INTO return_items VALUES (
                :item_id, :purchase_date, :region, :category,
                :item_price, :returned, NULLIF(:return_date, ''),
                NULLIF(:return_reason, '')
            )""",
            reader,
        )

    statements = [part.strip() for part in args.sql.read_text(encoding="utf-8").split(";") if part.strip()]
    for index, statement in enumerate(statements, start=1):
        cursor = connection.execute(statement)
        if cursor.description is None:
            continue
        headers = [column[0] for column in cursor.description]
        print(f"\nQuery {index}")
        print(" | ".join(headers))
        for row in cursor.fetchall():
            print(" | ".join("" if value is None else str(value) for value in row))

    connection.close()


if __name__ == "__main__":
    main()
