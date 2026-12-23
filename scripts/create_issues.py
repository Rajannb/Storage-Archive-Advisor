"""Create the weekly milestones and issues on GitHub. Safe to run twice: it skips what exists.

Needs the GitHub CLI, signed in (gh auth login). Run it from inside the repo:
    uv run python scripts/create_issues.py
"""

import json
import subprocess

MILESTONES = {
    "Week 1: scanner and savings": "2027-01-03",
    "Week 2: MCP server": "2027-01-10",
    "Week 3: report and accuracy test": "2027-01-17",
    "Week 4: real user and demo": "2027-01-24",
}

# (milestone number, title, what done means)
ISSUES = [
    (1, "Build read_csv", "Checklist tests 1, 3 and 4 pass."),
    (1, "Build find_stale_files", "Checklist tests 2 and 5 pass."),
    (
        1,
        "Build scan_folder",
        "Checklist tests 6 and 7 pass. One unreadable file does not stop the scan.",
    ),
    (1, "Build the savings math", "Checklist tests 8 to 12 pass."),
    (
        1,
        "Print stale files and savings from one command",
        "Results match docs/week-1-checklist.md.",
    ),
    (
        2,
        "Build the MCP server with four read-only tools",
        "summarize_storage, find_stale_files, estimate_savings and compare_archive_options work.",
    ),
    (
        2,
        "Limit the server to one folder",
        "Paths outside the chosen folder are refused, with a test.",
    ),
    (
        2,
        "Connect to Claude Desktop and ask 10 questions",
        "Answers and problems are written down in docs/.",
    ),
    (3, "Build advisor.py using the Claude API", "It calls the same functions as the MCP server."),
    (
        3,
        "Write the archive report skill",
        "It makes a one-page report with costs, risks and assumptions.",
    ),
    (3, "Hand-solve 25 test questions", "Includes 5 questions the data cannot answer."),
    (3, "Score two or three models", "Accuracy, cost and speed are in the README."),
    (4, "Run a session with a real user", "They agreed first, and their feedback is written down."),
    (4, "Fix the top three problems from the session", "Each fix links to the feedback behind it."),
    (4, "Record a two-minute demo and release version 1.0", "The README links to the demo."),
]


def gh(*args: str, text: str | None = None) -> str:
    result = subprocess.run(
        ["gh", *args], check=False, input=text, capture_output=True, text=True, encoding="utf-8"
    )
    if result.returncode != 0:
        raise SystemExit(f"GitHub CLI error: {result.stderr.strip()}")
    return result.stdout


def main() -> None:
    api = "repos/{owner}/{repo}/milestones"
    existing = {m["title"] for m in json.loads(gh("api", f"{api}?state=all&per_page=100"))}
    for title, due in MILESTONES.items():
        if title in existing:
            print(f"Already there: {title}")
            continue
        gh("api", api, "-f", f"title={title}", "-f", f"due_on={due}T12:00:00Z")
        print(f"Created milestone: {title}")

    found = json.loads(gh("issue", "list", "--state", "all", "--limit", "500", "--json", "title"))
    existing = {issue["title"] for issue in found}
    names = list(MILESTONES)
    for week, title, done in ISSUES:
        if title in existing:
            print(f"Already there: {title}")
            continue
        body = f"**Done when:** {done}\n"
        gh(
            "issue",
            "create",
            "--title",
            title,
            "--milestone",
            names[week - 1],
            "--body-file",
            "-",
            text=body,
        )
        print(f"Created issue: {title}")


if __name__ == "__main__":
    main()
