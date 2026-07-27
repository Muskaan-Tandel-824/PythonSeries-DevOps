# PythonSeries-DevOps

Python scripts written while learning DevOps fundamentals — starting from basic file automation and shell command execution, working toward real DevOps tooling (Docker, cloud, CI/CD).

## About

I'm a fresher learning DevOps. This repo tracks my hands-on practice — no copy-pasted tutorials, every script here is written and tested by me. Goal: build real automation skills, not just Python syntax.

## Structure

```
PythonSeries-DevOps/
├── file-automation/       # File read/write, log filtering, folder scanning, backups
├── subprocess-scripts/    # Running & parsing shell commands from Python
├── Loops/                 # Basic Python practice
├── conditional-statements/# Basic Python practice
├── functions/              # Basic Python practice
└── README.md
```

## Progress Log

| Day | Script | What it does | Status |
|-----|--------|---------------|--------|
| 1 | `file_counter.py` | Counts lines, words, characters in a file | ⬜ |
| 2 | `log_filter.py` | Extracts ERROR lines from a log file | ⬜ |
| 3 | `folder_scanner.py` | Lists files by extension in a folder | ⬜ |
| 4 | `word_count.py` | Finds most frequent word in a text file | ⬜ |
| 5 | `backup_script.py` | Copies files from one folder to another | ⬜ |
| 6 | `command_runner.py` | Runs a shell command and prints output | ⬜ |
| 7 | `ping_checker.py` | Checks if a site is up/down via ping | ⬜ |
| 8 | `disk_usage.py` | Parses `df -h` output for root partition usage | ⬜ |
| 9 | `multi_command.py` | Runs multiple commands, logs results to a report | ⬜ |
| 10 | `system_report.py` | Combines folder scan + disk usage into one report | ⬜ |

*(Update the Status column to ✅ as I complete each one.)*

## Why this repo

I'm learning Python specifically as a tool for DevOps automation — not as a standalone subject. Each script here solves a small real-world problem (log parsing, health checks, backups, system reports) that DevOps engineers actually handle day to day.

## Tech used

- Python 3
- Standard library: `os`, `subprocess`, `shutil`, `datetime`, `collections`
- (Later additions: `requests`, `PyYAML`, `boto3`, `docker` SDK)

## Next steps

- [ ] Add Docker automation scripts
- [ ] Add a monitoring bot with Slack alerts
- [ ] Set up a GitHub Actions CI pipeline to auto-run tests
