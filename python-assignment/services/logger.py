from datetime import datetime

def log_error(message):
    with open("data/errors.log", "a") as f:
        f.write(f"[{datetime.now().isoformat()}] ERROR: {message}\n")
