"""Checks on the sample data. These pass from day one."""

import csv
from pathlib import Path

SAMPLE = Path(__file__).parent.parent / "sample_data" / "files.csv"


def load_rows():
    with SAMPLE.open(encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def test_sample_has_500_unique_files():
    rows = load_rows()
    assert len(rows) == 500
    assert len({row["path"] for row in rows}) == 500


def test_sample_includes_messy_rows():
    rows = load_rows()
    assert sum(row["modified"] == "" for row in rows) == 8
    assert sum(row["size_bytes"] == "" for row in rows) == 4
