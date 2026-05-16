"""
Admin authentication: login, logout, password change, user management.
Passwords are stored as SHA-256 hashes.
"""

import json
import hashlib
import os
from utils import (header, prompt, error, success, warn, info,
                   pause, c, divider, timestamp)

USERS_FILE = os.path.join(os.path.dirname(__file__), "data", "users.json")

# Default admin created on first run
DEFAULT_ADMIN = {
    "admin": {
        "password": hashlib.sha256("admin123".encode()).hexdigest(),
        "role": "admin",
        "created_at": "2024-01-01 00:00:00",
        "last_login": None
    }
}


def _load_users():
    if not os.path.exists(USERS_FILE):
        _save_users(DEFAULT_ADMIN)
        return DEFAULT_ADMIN
    with open(USERS_FILE, "r") as f:
        return json.load(f)


def _save_users(users):
    os.makedirs(os.path.dirname(USERS_FILE), exist_ok=True)
    with open(USERS_FILE, "w") as f:
        json.dump(users, f, indent=2)


def _hash(password):
    return hashlib.sha256(password.encode()).hexdigest()


# ── Public API ─────────────────────────────────────────────────────────────────

def login():
    """Show login screen. Returns username on success, None on failure."""
    header("Admin Login")
    print(c("  Default credentials  →  admin / admin123\n", "yellow"))

    for attempt in range(3):
        username = prompt("Username")
        password = prompt("Password")

        users = _load_users()
        if username in users and users[username]["password"] == _hash(password):
            users[username]["last_login"] = timestamp()
            _save_users(users)
            success(f"Welcome back, {username}!")
            pause()
            return username

        remaining = 2 - attempt
        if remaining > 0:
            error(f"Invalid credentials. {remaining} attempt(s) left.")
        else:
            error("Too many failed attempts. Exiting.")

    return None


def change_password(current_user):
    header("Change Password")
    users = _load_users()

    old = prompt("Current password")
    if users[current_user]["password"] != _hash(old):
        error("Current password is incorrect.")
        pause()
        return

    new = prompt("New password (min 6 chars)")
    if len(new) < 6:
        error("Password must be at least 6 characters.")
        pause()
        return

    confirm = prompt("Confirm new password")
    if new != confirm:
        error("Passwords do not match.")
        pause()
        return

    users[current_user]["password"] = _hash(new)
    _save_users(users)
    success("Password changed successfully.")
    pause()


def add_user(current_user):
    """Admin can add new users."""
    header("Add New User")
    users = _load_users()

    if users[current_user]["role"] != "admin":
        error("Only admins can add users.")
        pause()
        return

    username = prompt("New username")
    if username in users:
        error("Username already exists.")
        pause()
        return

    password = prompt("Password (min 6 chars)")
    if len(password) < 6:
        error("Password too short.")
        pause()
        return

    role = prompt("Role (admin/viewer) [viewer]", required=False) or "viewer"
    if role not in ("admin", "viewer"):
        role = "viewer"

    users[username] = {
        "password": _hash(password),
        "role": role,
        "created_at": timestamp(),
        "last_login": None
    }
    _save_users(users)
    success(f"User '{username}' created with role '{role}'.")
    pause()


def list_users(current_user):
    from utils import print_table
    header("User Accounts")
    users = _load_users()

    rows = []
    for uname, data in users.items():
        marker = " ← you" if uname == current_user else ""
        rows.append([
            uname + marker,
            data["role"],
            data["created_at"],
            data["last_login"] or "Never"
        ])

    print_table(
        ["Username", "Role", "Created At", "Last Login"],
        rows,
        col_widths=[20, 10, 22, 22]
    )
    pause()


def get_role(username):
    users = _load_users()
    return users.get(username, {}).get("role", "viewer")
