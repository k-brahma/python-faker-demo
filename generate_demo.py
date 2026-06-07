"""Faker demo CSV generator.

This script fakes an existing base CSV into an output CSV.
"""

from __future__ import annotations

import csv
import random
import argparse
from pathlib import Path

from faker import Faker


DATA_DIR = Path("data")
RESULTS_DIR = Path("results")
BASE_FILE = DATA_DIR / "base.csv"
OUTPUT_FILE = RESULTS_DIR / "output.csv"
ROW_COUNT = 100
NAME_POOL_SIZE = 20
DEFAULT_LOCALE = "ja_JP"
DEFAULT_SEED = 42


def create_base_csv(
    base_path: Path,
    row_count: int,
    name_pool_size: int,
    locale: str,
) -> None:
    """Create base CSV with duplicated names.

    :param base_path: Path to write base CSV.
    :param row_count: Number of rows to generate.
    :param name_pool_size: Size of reusable name pool to force duplicates.
    :param locale: Faker locale.
    """
    faker = Faker(locale)
    name_pool = [faker.name() for _ in range(name_pool_size)]

    base_path.parent.mkdir(parents=True, exist_ok=True)
    with base_path.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=[
                "id",
                "customer_id",
                "name",
                "email",
                "phone",
                "tel_no",
                "address",
            ],
        )
        writer.writeheader()
        for index in range(1, row_count + 1):
            phone_number = faker.phone_number()
            writer.writerow(
                {
                    "id": index,
                    "customer_id": f"C{index:04d}",
                    "name": random.choice(name_pool),
                    "email": faker.email(),
                    "phone": phone_number,
                    "tel_no": phone_number,
                    "address": faker.address().replace("\n", " "),
                }
            )


def create_output_csv(
    base_path: Path,
    output_path: Path,
    locale: str,
    name_pool_size: int,
) -> None:
    """Read base CSV and output enriched Faker data.

    :param base_path: Input CSV path.
    :param output_path: Output CSV path.
    """
    faker = Faker(locale)
    output_name_pool = [faker.name() for _ in range(name_pool_size)]
    required_columns = ["id", "customer_id", "name", "email", "phone", "tel_no", "address"]

    with base_path.open("r", newline="", encoding="utf-8-sig") as in_file:
        reader = csv.DictReader(in_file)
        missing_columns = [col for col in required_columns if col not in (reader.fieldnames or [])]
        if missing_columns:
            missing_text = ", ".join(missing_columns)
            raise ValueError(
                f"base.csv is missing required columns: {missing_text}"
            )
        rows = list(reader)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", newline="", encoding="utf-8-sig") as out_file:
        writer = csv.DictWriter(
            out_file,
            fieldnames=["id", "customer_id", "name", "email", "phone", "tel_no", "address"],
        )
        writer.writeheader()
        for row in rows:
            phone_number = faker.phone_number()
            writer.writerow(
                {
                    "id": row["id"],
                    "customer_id": row["customer_id"],
                    "name": random.choice(output_name_pool),
                    "email": faker.email(),
                    "phone": phone_number,
                    "tel_no": phone_number,
                    "address": faker.address().replace("\n", " "),
                }
            )


def parse_args() -> argparse.Namespace:
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(
        description="Fake base.csv into output.csv with Faker."
    )
    parser.add_argument("--rows", type=int, default=ROW_COUNT, help="Number of rows.")
    parser.add_argument(
        "--name-pool-size",
        type=int,
        default=NAME_POOL_SIZE,
        help="Reusable name pool size (smaller means more duplicates).",
    )
    parser.add_argument("--seed", type=int, default=DEFAULT_SEED, help="Random seed.")
    parser.add_argument("--locale", default=DEFAULT_LOCALE, help="Faker locale.")
    parser.add_argument(
        "--create-base",
        action="store_true",
        help="Create base.csv before faking it.",
    )
    return parser.parse_args()


def main() -> None:
    """Fake base CSV into output CSV."""
    args = parse_args()
    random.seed(args.seed)
    Faker.seed(args.seed)

    if args.create_base:
        create_base_csv(BASE_FILE, args.rows, args.name_pool_size, args.locale)
        print(f"Created: {BASE_FILE}")
    elif not BASE_FILE.exists():
        raise FileNotFoundError(
            "data/base.csv was not found. Create it first with --create-base."
        )

    create_output_csv(BASE_FILE, OUTPUT_FILE, args.locale, args.name_pool_size)
    print(f"Created: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
