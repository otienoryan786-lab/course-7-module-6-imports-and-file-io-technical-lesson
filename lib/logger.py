"""Persist and search timestamped user actions."""

from pathlib import Path
from datetime import datetime


DEFAULT_LOG_FILE = Path(__file__).resolve().parent.parent / "data" / "user_logs.txt"


def log_action(action, log_file=DEFAULT_LOG_FILE):
    """Append an action and its current timestamp to a log file."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(log_file, "a", encoding="utf-8") as file:
        file.write(f"[{timestamp}] {action}\n")


def search_logs(keyword, log_file=DEFAULT_LOG_FILE):
    """Print log entries containing a keyword, ignoring letter case."""
    try:
        with open(log_file, encoding="utf-8") as file:
            for line in file:
                if keyword.lower() in line.lower():
                    print(line.strip())
    except FileNotFoundError:
        print("Log file not found.")