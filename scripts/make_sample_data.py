"""Create sample_data/files.csv: 500 made-up files. The same seed gives the same list every time."""

import csv
import random
from datetime import date, timedelta
from pathlib import Path

AS_OF = date(2026, 12, 28)
OUT = Path(__file__).resolve().parent.parent / "sample_data" / "files.csv"

# folder: (file name words, extensions, smallest MB, largest MB, oldest age in days)
FOLDERS = {
    "Finance": (["budget", "invoice", "payroll-summary", "audit"], ["xlsx", "pdf"], 1, 40, 2500),
    "Marketing": (
        ["campaign", "photo-shoot", "promo", "logo"],
        ["mp4", "psd", "jpg"],
        20,
        6000,
        2200,
    ),
    "Projects": (
        ["site-plan", "proposal", "render", "notes"],
        ["dwg", "pptx", "docx"],
        2,
        900,
        2800,
    ),
    "HR": (["handbook", "training", "onboarding"], ["pdf", "mp4", "docx"], 1, 1500, 1800),
    "Backups": (["server-image", "database"], ["bak", "zip"], 2000, 30000, 1500),
}


def main() -> None:
    rng = random.Random(2026)
    rows = []
    for number in range(1, 501):
        folder = rng.choices(list(FOLDERS), weights=[30, 25, 28, 12, 5])[0]
        words, extensions, low, high, oldest = FOLDERS[folder]
        # Squaring the random number makes small files more common than large ones.
        size_mb = low + (high - low) * rng.random() ** 2
        modified = AS_OF - timedelta(days=rng.randint(0, oldest))
        name = f"{rng.choice(words)}-{number:03d}.{rng.choice(extensions)}"
        rows.append([f"{folder}/{name}", str(round(size_mb * 1_000_000)), modified.isoformat()])

    # Real file lists are messy, so break a few rows on purpose.
    messy = rng.sample(range(500), 12)
    for index in messy[:8]:
        rows[index][2] = ""  # missing date
    for index in messy[8:]:
        rows[index][1] = ""  # missing size

    OUT.parent.mkdir(exist_ok=True)
    with OUT.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["path", "size_bytes", "modified"])
        writer.writerows(rows)
    print(f"Wrote {len(rows)} rows to {OUT}")


if __name__ == "__main__":
    main()
