"""
Backup and restore: create timestamped backups, list them, restore from one.
"""

import json
import os
import shutil
from utils import (header, success, error, warn, info, pause, c,
                   divider, print_table, timestamp, prompt_choice, prompt)

DATA_DIR   = os.path.join(os.path.dirname(__file__), "data")
BACKUP_DIR = os.path.join(DATA_DIR, "backups")
STUDENTS_FILE = os.path.join(DATA_DIR, "students.json")


def _ensure_backup_dir():
    os.makedirs(BACKUP_DIR, exist_ok=True)


def create_backup():
    header("Create Backup")
    _ensure_backup_dir()

    if not os.path.exists(STUDENTS_FILE):
        warn("No student data file found to back up.")
        pause()
        return

    ts = timestamp().replace(":", "-").replace(" ", "_")
    backup_name = f"students_backup_{ts}.json"
    backup_path = os.path.join(BACKUP_DIR, backup_name)

    shutil.copy2(STUDENTS_FILE, backup_path)
    success(f"Backup created: {backup_name}")
    info(f"Location: {backup_path}")
    pause()


def list_backups():
    _ensure_backup_dir()
    files = sorted(
        [f for f in os.listdir(BACKUP_DIR) if f.endswith(".json")],
        reverse=True
    )
    return files


def view_backups():
    header("Available Backups")
    backups = list_backups()

    if not backups:
        warn("No backups found.")
        pause()
        return

    rows = []
    for i, fname in enumerate(backups, 1):
        fpath = os.path.join(BACKUP_DIR, fname)
        size_kb = round(os.path.getsize(fpath) / 1024, 1)
        try:
            with open(fpath) as f:
                data = json.load(f)
            count = len(data)
        except Exception:
            count = "?"
        rows.append([str(i), fname[:45], f"{size_kb} KB", str(count)])

    print_table(
        ["#", "Filename", "Size", "Records"],
        rows,
        col_widths=[5, 47, 10, 10]
    )
    pause()


def restore_backup():
    header("Restore from Backup")
    backups = list_backups()

    if not backups:
        warn("No backups available to restore.")
        pause()
        return

    print(c("\n  Available backups:\n", "cyan"))
    for i, fname in enumerate(backups, 1):
        print(f"  {c(str(i), 'yellow')}. {fname}")

    print()
    while True:
        raw = input(c("  Enter backup number to restore (or 0 to cancel): ", "white")).strip()
        try:
            choice = int(raw)
            if choice == 0:
                warn("Restore cancelled.")
                pause()
                return
            if 1 <= choice <= len(backups):
                break
            error(f"Enter a number between 1 and {len(backups)}.")
        except ValueError:
            error("Enter a valid number.")

    selected = backups[choice - 1]
    backup_path = os.path.join(BACKUP_DIR, selected)

    confirm = input(c(f"\n  This will OVERWRITE current student data with '{selected}'.\n"
                      f"  Type 'YES' to confirm: ", "yellow")).strip()
    if confirm != "YES":
        warn("Restore cancelled.")
        pause()
        return

    # Back up current data before restoring
    if os.path.exists(STUDENTS_FILE):
        ts = timestamp().replace(":", "-").replace(" ", "_")
        pre_restore = os.path.join(BACKUP_DIR, f"pre_restore_{ts}.json")
        shutil.copy2(STUDENTS_FILE, pre_restore)
        info(f"Current data backed up as: pre_restore_{ts}.json")

    shutil.copy2(backup_path, STUDENTS_FILE)
    success(f"Data restored from: {selected}")
    pause()


def auto_backup():
    """Called silently on exit to keep a rolling backup."""
    _ensure_backup_dir()
    if not os.path.exists(STUDENTS_FILE):
        return
    ts = timestamp().replace(":", "-").replace(" ", "_")
    backup_path = os.path.join(BACKUP_DIR, f"auto_backup_{ts}.json")
    shutil.copy2(STUDENTS_FILE, backup_path)

    # Keep only the 10 most recent auto backups
    auto_files = sorted(
        [f for f in os.listdir(BACKUP_DIR) if f.startswith("auto_backup_")],
        reverse=True
    )
    for old in auto_files[10:]:
        os.remove(os.path.join(BACKUP_DIR, old))
