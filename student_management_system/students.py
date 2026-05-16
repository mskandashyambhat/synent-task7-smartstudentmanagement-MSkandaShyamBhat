"""
Core student CRUD operations and data persistence (JSON).
"""

import json
import os
from utils import (header, prompt, prompt_int, prompt_float, prompt_choice,
                   error, success, warn, info, pause, c, divider,
                   validate_email, validate_phone, validate_student_id,
                   print_table, gpa_to_grade, attendance_label, today, timestamp)

DATA_FILE = os.path.join(os.path.dirname(__file__), "data", "students.json")

DEPARTMENTS = [
    "Computer Science", "Information Technology", "Electronics",
    "Mechanical", "Civil", "Business Administration", "Mathematics"
]


# ── Persistence ────────────────────────────────────────────────────────────────

def load_students():
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_students(students):
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    with open(DATA_FILE, "w") as f:
        json.dump(students, f, indent=2)


# ── Student form ───────────────────────────────────────────────────────────────

def _collect_student_data(existing=None):
    """
    Collect student fields interactively.
    Pass existing dict to pre-fill defaults for updates.
    Returns a dict or None if user cancels.
    """
    e = existing or {}

    print(c("\n  Fill in student details (press Enter to keep current value for updates)\n", "cyan"))

    # Full name
    name = prompt(f"Full Name [{e.get('name', '')}]", required=not bool(e))
    if not name and e:
        name = e["name"]

    # Age
    while True:
        raw = prompt(f"Age [{e.get('age', '')}]", required=not bool(e))
        if not raw and e:
            age = e["age"]
            break
        try:
            age = int(raw)
            if 10 <= age <= 60:
                break
            error("Age must be between 10 and 60.")
        except ValueError:
            error("Enter a valid integer.")

    # Department
    print(c("\n  Departments:", "cyan"))
    for i, dept in enumerate(DEPARTMENTS, 1):
        print(f"    {c(str(i), 'yellow')}. {dept}")
    current_dept = e.get("department", "")
    while True:
        raw = prompt(f"Department number [{current_dept}]", required=not bool(e))
        if not raw and e:
            department = e["department"]
            break
        try:
            idx = int(raw) - 1
            if 0 <= idx < len(DEPARTMENTS):
                department = DEPARTMENTS[idx]
                break
            error(f"Enter a number between 1 and {len(DEPARTMENTS)}.")
        except ValueError:
            error("Enter a valid number.")

    # Semester
    while True:
        raw = prompt(f"Semester (1-8) [{e.get('semester', '')}]", required=not bool(e))
        if not raw and e:
            semester = e["semester"]
            break
        try:
            semester = int(raw)
            if 1 <= semester <= 8:
                break
            error("Semester must be between 1 and 8.")
        except ValueError:
            error("Enter a valid integer.")

    # GPA
    while True:
        raw = prompt(f"GPA (0.0 - 4.0) [{e.get('gpa', '')}]", required=not bool(e))
        if not raw and e:
            gpa = e["gpa"]
            break
        try:
            gpa = float(raw)
            if 0.0 <= gpa <= 4.0:
                break
            error("GPA must be between 0.0 and 4.0.")
        except ValueError:
            error("Enter a valid number.")

    # Attendance
    while True:
        raw = prompt(f"Attendance % (0-100) [{e.get('attendance', '')}]", required=not bool(e))
        if not raw and e:
            attendance = e["attendance"]
            break
        try:
            attendance = float(raw)
            if 0.0 <= attendance <= 100.0:
                break
            error("Attendance must be between 0 and 100.")
        except ValueError:
            error("Enter a valid number.")

    # Email
    while True:
        raw = prompt(f"Email [{e.get('email', '')}]", required=not bool(e))
        if not raw and e:
            email = e["email"]
            break
        if validate_email(raw):
            email = raw
            break
        error("Enter a valid email address.")

    # Phone
    while True:
        raw = prompt(f"Phone [{e.get('phone', '')}]", required=not bool(e))
        if not raw and e:
            phone = e["phone"]
            break
        if validate_phone(raw):
            phone = raw
            break
        error("Enter a valid phone number (7-15 digits).")

    # Address
    address = prompt(f"Address [{e.get('address', '')}]", required=not bool(e))
    if not address and e:
        address = e["address"]

    return {
        "name":       name,
        "age":        age,
        "department": department,
        "semester":   semester,
        "gpa":        round(gpa, 2),
        "attendance": round(attendance, 1),
        "email":      email,
        "phone":      phone,
        "address":    address,
    }


# ── CRUD ───────────────────────────────────────────────────────────────────────

def add_student():
    header("Add New Student")
    students = load_students()

    # Student ID
    while True:
        sid = prompt("Student ID (format: STU0001)").upper()
        if not validate_student_id(sid):
            error("ID must be in format STU followed by 4 digits (e.g. STU0042).")
            continue
        if sid in students:
            error(f"Student ID '{sid}' already exists. Use a unique ID.")
            continue
        break

    data = _collect_student_data()
    if data is None:
        return

    data["student_id"]  = sid
    data["enrolled_on"] = today()
    data["updated_at"]  = timestamp()
    data["attendance_log"] = []   # list of {"date": ..., "status": "P"/"A"}

    students[sid] = data
    save_students(students)
    success(f"Student {sid} – {data['name']} added successfully.")
    pause()


def update_student():
    header("Update Student Record")
    students = load_students()

    if not students:
        warn("No student records found.")
        pause()
        return

    sid = prompt("Enter Student ID to update").upper()
    if sid not in students:
        error(f"No student found with ID '{sid}'.")
        pause()
        return

    print(c(f"\n  Updating record for: {students[sid]['name']} ({sid})", "cyan"))
    data = _collect_student_data(existing=students[sid])
    if data is None:
        return

    data["student_id"]     = sid
    data["enrolled_on"]    = students[sid]["enrolled_on"]
    data["updated_at"]     = timestamp()
    data["attendance_log"] = students[sid].get("attendance_log", [])

    students[sid] = data
    save_students(students)
    success(f"Record for {sid} updated successfully.")
    pause()


def delete_student():
    header("Delete Student Record")
    students = load_students()

    if not students:
        warn("No student records found.")
        pause()
        return

    sid = prompt("Enter Student ID to delete").upper()
    if sid not in students:
        error(f"No student found with ID '{sid}'.")
        pause()
        return

    name = students[sid]["name"]
    confirm = prompt(f"Type '{sid}' again to confirm deletion").upper()
    if confirm != sid:
        warn("Deletion cancelled.")
        pause()
        return

    del students[sid]
    save_students(students)
    success(f"Student {sid} – {name} deleted.")
    pause()


def view_all_students():
    header("All Student Records")
    students = load_students()

    if not students:
        warn("No student records found.")
        pause()
        return

    rows = []
    for s in students.values():
        rows.append([
            s["student_id"],
            s["name"],
            s["age"],
            s["department"][:14],
            s["semester"],
            f"{s['gpa']:.2f} ({gpa_to_grade(s['gpa'])})",
            f"{s['attendance']:.1f}%",
        ])

    print_table(
        ["ID", "Name", "Age", "Department", "Sem", "GPA", "Attendance"],
        rows,
        col_widths=[10, 22, 5, 16, 5, 14, 12]
    )
    info(f"Total students: {len(students)}")
    pause()


def view_student_detail():
    header("Student Detail View")
    students = load_students()

    sid = prompt("Enter Student ID").upper()
    if sid not in students:
        error(f"No student found with ID '{sid}'.")
        pause()
        return

    s = students[sid]
    divider("─", 50, "cyan")
    fields = [
        ("Student ID",   s["student_id"]),
        ("Full Name",    s["name"]),
        ("Age",          s["age"]),
        ("Department",   s["department"]),
        ("Semester",     s["semester"]),
        ("GPA",          f"{s['gpa']:.2f}  Grade: {gpa_to_grade(s['gpa'])}"),
        ("Attendance",   f"{s['attendance']:.1f}%  Status: {attendance_label(s['attendance'])}"),
        ("Email",        s["email"]),
        ("Phone",        s["phone"]),
        ("Address",      s["address"]),
        ("Enrolled On",  s["enrolled_on"]),
        ("Last Updated", s["updated_at"]),
    ]
    for label, value in fields:
        print(f"  {c(label + ':', 'cyan', bold=True):<30} {value}")
    divider("─", 50, "cyan")
    pause()


# ── Search & Sort ──────────────────────────────────────────────────────────────

def search_students():
    header("Search Students")
    students = load_students()

    if not students:
        warn("No student records found.")
        pause()
        return

    query = prompt("Search by ID or Name").strip().lower()
    results = [
        s for s in students.values()
        if query in s["student_id"].lower() or query in s["name"].lower()
    ]

    if not results:
        warn(f"No students matched '{query}'.")
        pause()
        return

    rows = [[s["student_id"], s["name"], s["department"][:14],
             s["semester"], f"{s['gpa']:.2f}", f"{s['attendance']:.1f}%"]
            for s in results]

    print_table(
        ["ID", "Name", "Department", "Sem", "GPA", "Attendance"],
        rows,
        col_widths=[10, 22, 16, 5, 8, 12]
    )
    info(f"{len(results)} result(s) found.")
    pause()


def sort_students():
    header("Sort Students")
    students = load_students()

    if not students:
        warn("No student records found.")
        pause()
        return

    choice = prompt_choice("Sort by", [
        ("1", "GPA (highest first)"),
        ("2", "GPA (lowest first)"),
        ("3", "Name (A → Z)"),
        ("4", "Name (Z → A)"),
        ("5", "Attendance (highest first)"),
    ])

    key_map = {
        "1": (lambda s: s["gpa"],        True),
        "2": (lambda s: s["gpa"],        False),
        "3": (lambda s: s["name"].lower(), False),
        "4": (lambda s: s["name"].lower(), True),
        "5": (lambda s: s["attendance"], True),
    }
    key_fn, reverse = key_map[choice]
    sorted_list = sorted(students.values(), key=key_fn, reverse=reverse)

    rows = [[s["student_id"], s["name"], s["department"][:14],
             f"{s['gpa']:.2f} ({gpa_to_grade(s['gpa'])})", f"{s['attendance']:.1f}%"]
            for s in sorted_list]

    print_table(
        ["ID", "Name", "Department", "GPA", "Attendance"],
        rows,
        col_widths=[10, 22, 16, 14, 12]
    )
    pause()


# ── Attendance tracking ────────────────────────────────────────────────────────

def mark_attendance():
    header("Mark Attendance")
    students = load_students()

    if not students:
        warn("No student records found.")
        pause()
        return

    sid = prompt("Enter Student ID").upper()
    if sid not in students:
        error(f"No student found with ID '{sid}'.")
        pause()
        return

    s = students[sid]
    date = today()

    # Check if already marked today
    already = [log for log in s.get("attendance_log", []) if log["date"] == date]
    if already:
        warn(f"Attendance for {sid} already marked today ({date}) as '{already[0]['status']}'.")
        overwrite = prompt("Overwrite? (y/n)", required=False).lower()
        if overwrite != "y":
            pause()
            return
        s["attendance_log"] = [l for l in s["attendance_log"] if l["date"] != date]

    status = prompt_choice("Status", [("P", "Present"), ("A", "Absent"), ("L", "Leave")])
    s["attendance_log"].append({"date": date, "status": status})

    # Recalculate attendance percentage from log
    log = s["attendance_log"]
    if log:
        present = sum(1 for l in log if l["status"] == "P")
        s["attendance"] = round((present / len(log)) * 100, 1)

    students[sid] = s
    save_students(students)
    success(f"Attendance marked: {sid} – {s['name']} → {status} on {date}")
    info(f"Updated attendance: {s['attendance']:.1f}%")
    pause()


def view_attendance_log():
    header("Attendance Log")
    students = load_students()

    sid = prompt("Enter Student ID").upper()
    if sid not in students:
        error(f"No student found with ID '{sid}'.")
        pause()
        return

    s = students[sid]
    log = s.get("attendance_log", [])

    if not log:
        warn("No attendance records found for this student.")
        pause()
        return

    print(c(f"\n  {s['name']} ({sid})  –  Overall: {s['attendance']:.1f}%\n", "cyan"))

    rows = [[entry["date"], entry["status"],
             c("Present", "green") if entry["status"] == "P"
             else (c("Leave", "yellow") if entry["status"] == "L"
                   else c("Absent", "red"))]
            for entry in sorted(log, key=lambda x: x["date"], reverse=True)]

    print_table(["Date", "Code", "Status"], rows, col_widths=[14, 8, 12])
    pause()
