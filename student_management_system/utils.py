"""
Utility functions: formatting, validation, table display, colors.
"""

import os
import re
from datetime import datetime

try:
    from colorama import init, Fore, Style
    init(autoreset=True)
    COLOR = True
except ImportError:
    COLOR = False


# ── Color helpers ──────────────────────────────────────────────────────────────

def c(text, color="white", bold=False):
    if not COLOR:
        return str(text)
    colors = {
        "red":     Fore.RED,
        "green":   Fore.GREEN,
        "yellow":  Fore.YELLOW,
        "blue":    Fore.BLUE,
        "cyan":    Fore.CYAN,
        "magenta": Fore.MAGENTA,
        "white":   Fore.WHITE,
    }
    style = Style.BRIGHT if bold else ""
    return f"{style}{colors.get(color, Fore.WHITE)}{text}{Style.RESET_ALL}"


def success(msg): print(c(f"  ✔  {msg}", "green", bold=True))
def error(msg):   print(c(f"  ✘  {msg}", "red",   bold=True))
def warn(msg):    print(c(f"  ⚠  {msg}", "yellow"))
def info(msg):    print(c(f"  ℹ  {msg}", "cyan"))


# ── Screen helpers ─────────────────────────────────────────────────────────────

def clear():
    os.system("cls" if os.name == "nt" else "clear")


def divider(char="─", width=72, color="blue"):
    print(c(char * width, color))


def header(title):
    clear()
    divider("═", 72, "cyan")
    print(c(f"{'Smart Student Management System':^72}", "cyan", bold=True))
    print(c(f"{title:^72}", "yellow"))
    divider("═", 72, "cyan")
    print()


def pause():
    input(c("\n  Press Enter to continue...", "magenta"))


# ── Input helpers ──────────────────────────────────────────────────────────────

def prompt(label, required=True):
    while True:
        val = input(c(f"  {label}: ", "white")).strip()
        if val or not required:
            return val
        error("This field is required.")


def prompt_int(label, min_val=None, max_val=None):
    while True:
        raw = prompt(label)
        try:
            n = int(raw)
            if min_val is not None and n < min_val:
                error(f"Must be at least {min_val}.")
                continue
            if max_val is not None and n > max_val:
                error(f"Must be at most {max_val}.")
                continue
            return n
        except ValueError:
            error("Please enter a valid integer.")


def prompt_float(label, min_val=0.0, max_val=None):
    while True:
        raw = prompt(label)
        try:
            n = float(raw)
            if n < min_val:
                error(f"Must be at least {min_val}.")
                continue
            if max_val is not None and n > max_val:
                error(f"Must be at most {max_val}.")
                continue
            return n
        except ValueError:
            error("Please enter a valid number.")


def prompt_choice(label, choices):
    """choices: list of (key, label) tuples. Returns chosen key (uppercase)."""
    print()
    for key, lbl in choices:
        print(c(f"  [{key}]", "yellow") + f" {lbl}")
    print()
    valid_upper = [str(k).upper() for k, _ in choices]
    while True:
        val = prompt(label).upper()
        if val in valid_upper:
            return val
        error(f"Choose one of: {', '.join(str(k) for k, _ in choices)}")


# ── Validation ─────────────────────────────────────────────────────────────────

def validate_email(email):
    return bool(re.match(r"^[\w\.\-]+@[\w\.\-]+\.\w{2,}$", email))


def validate_phone(phone):
    return bool(re.match(r"^\+?[\d\s\-]{7,15}$", phone))


def validate_student_id(sid):
    # Format: STU followed by 4 digits, e.g. STU0042
    return bool(re.match(r"^STU\d{4}$", sid.upper()))


# ── Table printer ──────────────────────────────────────────────────────────────

def print_table(headers, rows, col_widths=None):
    """
    Prints a bordered table.
    headers    : list of column header strings
    rows       : list of lists (each inner list = one row)
    col_widths : optional list of ints to override auto-sizing
    """
    if not col_widths:
        col_widths = []
        for i, h in enumerate(headers):
            max_data = max((len(str(r[i])) for r in rows), default=0)
            col_widths.append(min(max(len(str(h)), max_data) + 2, 28))

    def fmt_row(row, color="white", bold=False):
        cells = []
        for i, cell in enumerate(row):
            text = str(cell)[: col_widths[i] - 1].ljust(col_widths[i])
            cells.append(c(text, color, bold))
        print("  " + c("│", "blue") + c("│", "blue").join(cells) + c("│", "blue"))

    sep = "  " + c("├" + "┼".join("─" * w for w in col_widths) + "┤", "blue")
    top = "  " + c("┌" + "┬".join("─" * w for w in col_widths) + "┐", "blue")
    bot = "  " + c("└" + "┴".join("─" * w for w in col_widths) + "┘", "blue")

    print(top)
    fmt_row(headers, color="cyan", bold=True)
    print(sep)
    if rows:
        for row in rows:
            fmt_row(row)
    else:
        empty = ["No records found."] + [""] * (len(headers) - 1)
        fmt_row(empty, color="yellow")
    print(bot)


# ── Misc helpers ───────────────────────────────────────────────────────────────

def timestamp():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def today():
    return datetime.now().strftime("%Y-%m-%d")


def gpa_to_grade(gpa):
    if gpa >= 3.7: return "A+"
    if gpa >= 3.3: return "A"
    if gpa >= 3.0: return "A-"
    if gpa >= 2.7: return "B+"
    if gpa >= 2.3: return "B"
    if gpa >= 2.0: return "B-"
    if gpa >= 1.7: return "C+"
    if gpa >= 1.3: return "C"
    if gpa >= 1.0: return "D"
    return "F"


def attendance_label(pct):
    if pct >= 90: return c("Excellent", "green",  bold=True)
    if pct >= 75: return c("Good",      "cyan")
    if pct >= 60: return c("Average",   "yellow")
    return c("Low ⚠",  "red", bold=True)
