# Storage Archive Advisor

Helps a small organization decide which old files to archive, and estimates what that would save.

**Status: in progress.** The sample data and project setup are in place. The scanner and savings math are being built now.

## The problem

Shared drives fill up with files nobody has touched in years, and the organization keeps paying full price to store them. Cheaper archive storage exists, but someone has to work out which files qualify, what the move would save, and whether it is worth it.

## What it will do

1. Scan a folder or a file list for size, type and last-modified date.
2. Answer questions such as "What hasn't been touched in two years, and what is it costing us?"
3. Compare archive options using prices the user enters.
4. Write a one-page recommendation for a manager.

## What it won't do

- **It never moves, changes or deletes a file.** It only recommends, and a person decides.
- **The AI never does the math.** Every dollar figure comes from a tested Python function.
- **It never reads what is inside a file.** It only uses names, sizes and dates.

## Roadmap

- [ ] **Week 1:** file scanner and savings math, with tests and no AI
- [ ] **Week 2:** Model Context Protocol (MCP) server so Claude can use the tools
- [ ] **Week 3:** written report, and an accuracy test on 25 hand-solved questions
- [ ] **Week 4:** trial with a real user, and a demo video

## Run it

You need [Git](https://git-scm.com/) and [uv](https://docs.astral.sh/uv/).

```
git clone https://github.com/Rajannb/storage-archive-advisor.git
cd storage-archive-advisor
uv sync
uv run pytest
```

## Sample data

Everything in `sample_data/` is made up by `scripts/make_sample_data.py`. It has no real company files, names or prices.

## Design notes

See [docs/decisions.md](docs/decisions.md) for the main choices and the reasons behind them.
