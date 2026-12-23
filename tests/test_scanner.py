"""Scanner tests. Delete a test's skip line once you have built the function it checks."""

from datetime import date
from pathlib import Path

import pytest

from storage_archive_advisor.scanner import find_stale_files, read_csv

SMALL = Path(__file__).parent / "data" / "small_files.csv"
AS_OF = date(2026, 12, 28)


@pytest.mark.skip(reason="Week 1: build read_csv, then delete this line")
def test_read_csv_keeps_good_rows_and_reports_bad_ones():
    result = read_csv(SMALL)
    assert len(result.records) == 6  # 7 rows, 1 has no size
    assert len(result.problems) == 1


@pytest.mark.skip(reason="Week 1: build find_stale_files, then delete this line")
def test_stale_files_are_at_least_730_days_old_and_largest_first():
    stale = find_stale_files(read_csv(SMALL).records, as_of=AS_OF)
    assert [record.path for record in stale] == [
        "Marketing/promo.mp4",
        "Finance/budget-2020.xlsx",
        "Projects/exactly-two-years.dwg",
    ]


# Write checklist tests 3 to 7 here. See docs/week-1-checklist.md.
