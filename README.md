# Technical Lesson: Imports & File I/O

This application demonstrates how Python modules, command-line arguments, and
file I/O can work together in a small user-log manager.

## Application functionality

The CLI can:

- Append a timestamped action to `data/user_logs.txt`.
- Search the log for a keyword without regard to letter case.
- Print a clear message when the log file is missing.
- Display command help when no subcommand is supplied.

The application uses `lib/logger.py` for reusable file operations and
`lib/main.py` for argument parsing and command dispatch. Importing the logger
module does not create log entries or print search results; those actions occur
only when a CLI command is run.

## Project structure

```text
lib/
  logger.py  # Reusable log-writing and searching functions
  main.py    # argparse-based CLI entry point
data/
  user_logs.txt  # Persistent log entries
```

## Setup

The Pipenv configuration targets Python 3.10, and the CLI uses only the Python
standard library.

```bash
pipenv install
pipenv shell
```

You can also run the application directly with your system Python:

```bash
python3 lib/main.py --help
```

## Usage

### Log an action

```bash
python3 lib/main.py log "testing code"
python3 lib/main.py log "deploying code"
```

Each command appends a line like:

```text
[2026-12-14 15:04:56] testing code
```

The timestamp uses the local system time and the format `YYYY-MM-DD HH:MM:SS`.

### Search for a keyword

```bash
python3 lib/main.py search "code"
python3 lib/main.py search "DEPLOYING"
```

The search is case-insensitive and prints each matching line. It prints nothing
when no entries match.

### View command help

```bash
python3 lib/main.py --help
```

## Completed CLI example

![Completed CLI example](docs/cli-screenshot.png)

The example shows the help output followed by logging and searching for an
action.

## Code intent and documentation

- `log_action(action, log_file=DEFAULT_LOG_FILE)` appends one timestamped entry
  with UTF-8 encoding.
- `search_logs(keyword, log_file=DEFAULT_LOG_FILE)` reads entries and prints
  case-insensitive matches.
- `DEFAULT_LOG_FILE` is resolved from the module location, so commands work
  regardless of the directory from which the script is launched.
- `main()` defines the CLI commands and delegates file operations to the logger
  module.
- Function and module docstrings describe each unit's responsibility, while
  the README explains how the application behaves from a user's perspective.

## File I/O best practices used

- Use `with open()` so files close automatically.
- Specify `encoding="utf-8"` for predictable text handling.
- Resolve the default file path from `__file__` instead of relying on the current
  working directory.
- Catch `FileNotFoundError` at the user-facing file operation.
- Keep reusable file logic separate from CLI argument parsing.
- Avoid import-time side effects so modules remain safe to import and test.

## Learning goals

- Use Python's import system to organize reusable code.
- Read and append to external files safely.
- Handle missing files without crashing the application.
- Build a small CLI with `argparse`.
- Document code intent for other developers and explain application behavior
  for users.
