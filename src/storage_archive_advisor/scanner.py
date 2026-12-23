"""Read file details from a CSV list or a folder. Never opens, moves or changes a file."""

from dataclasses import dataclass, field
from datetime import date
from pathlib import Path


@dataclass(frozen=True)
class FileRecord:
    path: str
    size_bytes: int
    modified: date | None  # None when the date is missing


@dataclass
class ScanResult:
    records: list[FileRecord] = field(default_factory=list)
    problems: list[str] = field(default_factory=list)  # one message per row or file skipped


def read_csv(csv_path: Path) -> ScanResult:
    """Read a CSV with the columns path, size_bytes and modified (YYYY-MM-DD).

    - A blank date is allowed: keep the record with modified=None.
    - A blank or invalid size is not: skip the row and add a message to problems.
    """
    raise NotImplementedError("Week 1: build read_csv")


def scan_folder(folder: Path) -> ScanResult:
    """Look through a folder and its subfolders.

    If a file or folder can't be read, add a message to problems and keep going.
    """
    raise NotImplementedError("Week 1: build scan_folder")


def find_stale_files(records: list[FileRecord], as_of: date, days: int = 730) -> list[FileRecord]:
    """Return files last modified at least `days` days before `as_of`, largest first.

    Files with no date are never called stale, because we don't know.
    """
    raise NotImplementedError("Week 1: build find_stale_files")
