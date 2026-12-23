# Week 1 checklist: scanner and savings math

Work from top to bottom. For each test, delete its skip line (or write the test), watch it fail, then write code until it passes.

Rules to follow:

- Compare every file against the fixed date **2026-12-28**, so answers don't change from day to day.
- A file is stale when it was last modified **730 or more days** earlier, which is on or before 2024-12-28.
- 1 GB = 1,000,000,000 bytes.

## Scanner tests (`tests/test_scanner.py`)

- [ ] 1. `read_csv` keeps 6 records from `small_files.csv` and reports 1 problem. *Already written.*
- [ ] 2. `find_stale_files` returns 3 files, largest first. *Already written.*
- [ ] 3. A row with a blank date is kept, with `modified` set to `None`.
- [ ] 4. A row whose size is text, such as `abc`, or below zero is skipped and reported.
- [ ] 5. A file with no date is never in the stale list.
- [ ] 6. `scan_folder` finds files in subfolders. Use pytest's `tmp_path` to make a test folder.
- [ ] 7. `scan_folder` on an empty folder returns no records and no problems.

## Savings tests (`tests/test_savings.py`)

- [ ] 8. 1,000 GB at $0.20 moving to $0.05 saves $1,800 a year. *Already written.*
- [ ] 9. $1,800 minus a $100 move and $40 retrieval is $1,660. *Already written.*
- [ ] 10. `total_gb([2_000_000_000, 5_000_000_000, 1_000_000_000])` is 8. An empty list is 0.
- [ ] 11. An archive price above the current price gives a negative answer, not an error.
- [ ] 12. A negative size or price raises `ValueError`.

## Finish line

One command prints the stale files and yearly savings:

```
uv run storage-archive-advisor sample_data/files.csv
```

Your results for the full sample should match these:

| Check | Expected |
|---|---|
| Rows kept | 496 |
| Rows skipped for a missing size | 4 |
| Rows kept with no date | 8 |
| Stale files | 310 |
| Stale size | 377.68 GB |
| Largest stale file | `Backups/database-173.bak` |

| Using `sample_data/prices.csv` | Archive A | Archive B |
|---|---|---|
| Yearly savings | $679.83 | $815.79 |
| First-year net | $539.83 | $545.79 |

Archive B saves $136 more a year before fees, but only about $6 more in the first year after them. Your week 3 report should be able to explain why.
