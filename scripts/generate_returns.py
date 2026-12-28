#!/usr/bin/env python3
"""Generate a small, deterministic synthetic retail returns dataset."""

import argparse
import csv
import random
from datetime import date, timedelta
from pathlib import Path


SEED = 20261228
ROW_COUNT = 500
CATEGORIES = ("Beauty", "Clothing", "Electronics", "Grocery", "Home")
REGIONS = ("East", "North", "South", "West")
RETURN_COUNT_PER_25 = {
    "Beauty": {"East": 2, "North": 2, "South": 2, "West": 2},
    "Clothing": {"East": 3, "North": 3, "South": 3, "West": 3},
    "Electronics": {"East": 4, "North": 4, "South": 4, "West": 4},
    "Grocery": {"East": 1, "North": 1, "South": 1, "West": 1},
    "Home": {"East": 3, "North": 2, "South": 2, "West": 2},
}
REASONS = {
    "Beauty": (("Changed mind", 0.35), ("Quality concern", 0.35), ("Wrong item", 0.15), ("Damaged item", 0.15)),
    "Clothing": (("Size or fit", 0.55), ("Changed mind", 0.20), ("Quality concern", 0.15), ("Wrong item", 0.10)),
    "Electronics": (("Damaged item", 0.35), ("Quality concern", 0.30), ("Changed mind", 0.20), ("Wrong item", 0.15)),
    "Grocery": (("Damaged item", 0.25), ("Quality concern", 0.35), ("Changed mind", 0.20), ("Wrong item", 0.20)),
    "Home": (("Damaged item", 0.35), ("Changed mind", 0.25), ("Quality concern", 0.20), ("Wrong item", 0.20)),
}
PRICE_RANGE = {
    "Beauty": (5.0, 80.0),
    "Clothing": (10.0, 180.0),
    "Electronics": (25.0, 900.0),
    "Grocery": (2.0, 60.0),
    "Home": (8.0, 350.0),
}
FIELDS = (
    "item_id",
    "purchase_date",
    "region",
    "category",
    "item_price",
    "returned",
    "return_date",
    "return_reason",
)


def choose_weighted(rng, choices):
    """Choose one (value, weight) pair without external dependencies."""
    point = rng.random() * sum(weight for _, weight in choices)
    for value, weight in choices:
        point -= weight
        if point < 0:
            return value
    return choices[-1][0]


def make_rows():
    rng = random.Random(SEED)
    start = date(2025, 1, 1)
    end = date(2025, 6, 30)
    date_span = (end - start).days
    rows = []
    items_per_group = ROW_COUNT // (len(CATEGORIES) * len(REGIONS))
    number = 1

    if items_per_group * len(CATEGORIES) * len(REGIONS) != ROW_COUNT:
        raise ValueError("ROW_COUNT must divide evenly across category-region groups")

    for category in CATEGORIES:
        for region in REGIONS:
            return_count = RETURN_COUNT_PER_25[category][region]
            if return_count > items_per_group:
                raise ValueError(f"Too many returns configured for {category} in {region}")
            returned_indexes = set(rng.sample(range(items_per_group), return_count))

            for index in range(items_per_group):
                purchase_date = start + timedelta(days=rng.randint(0, date_span))
                returned = int(index in returned_indexes)
                return_date = ""
                return_reason = ""

                if returned:
                    return_date = (purchase_date + timedelta(days=rng.randint(1, 30))).isoformat()
                    return_reason = choose_weighted(rng, REASONS[category])

                rows.append(
                    {
                        "item_id": f"ITEM-{number:04d}",
                        "purchase_date": purchase_date.isoformat(),
                        "region": region,
                        "category": category,
                        "item_price": f"{rng.uniform(*PRICE_RANGE[category]):.2f}",
                        "returned": returned,
                        "return_date": return_date,
                        "return_reason": return_reason,
                    }
                )
                number += 1

    rng.shuffle(rows)

    return rows


def main():
    default_output = Path(__file__).resolve().parents[1] / "data" / "returns.csv"
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=default_output, help="CSV output path")
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)

    with args.output.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(make_rows())

    print(f"Generated {ROW_COUNT} synthetic item rows: {args.output}")


if __name__ == "__main__":
    main()
