import shutil
import os
from datetime import datetime

DATA_FILE = "data/expenses.csv"
BACKUP_FOLDER = "backup"

os.makedirs(BACKUP_FOLDER, exist_ok=True)


def create_backup():
    if not os.path.exists(DATA_FILE):
        print("No data file found to backup.")
        return

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_file = f"{BACKUP_FOLDER}/expenses_backup_{timestamp}.csv"

    shutil.copy(DATA_FILE, backup_file)

    print("Backup created successfully.")
    print(f"Location: {backup_file}")
