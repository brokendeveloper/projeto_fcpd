import time
import os
from datetime import datetime

DATA_DIR = "/data"
FILE_PATH = os.path.join(DATA_DIR, "persistence_log.txt")

# Ensure directory exists
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

print(f"App started. Writing to {FILE_PATH}...")

while True:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"Log entry at {timestamp}\n"
    
    with open(FILE_PATH, "a") as f:
        f.write(log_entry)
        print(f"Written: {log_entry.strip()}")
    
    time.sleep(5)

