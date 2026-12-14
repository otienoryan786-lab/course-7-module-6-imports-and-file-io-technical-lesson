from datetime import datetime


def log_action(action):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("user_logs.txt", "a") as file:
        file.write(f"[{timestamp}] {action}\n")

log_action("User logged in")
log_action("User updated profile")

def search_logs(keyword, log_file):
    """Search the log file for lines that match a keyword."""
    try:
        with open(log_file) as file:
            for line in file:
                if keyword in line:
                    print(line.strip())
    except FileNotFoundError:
        print("Log file not found.")
        
search_logs("profile")