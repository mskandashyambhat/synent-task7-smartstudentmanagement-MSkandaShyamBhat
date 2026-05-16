"""
Export and report generation: CSV export, JSON export, summary report, report card.
"""

import csv
import json
import os
from utils import (header, success, warn, error, info, pause, c,
                   divider, gpa_to_grade, timestamp, today)
from students import load_students

EXPORT_DIR = os.path.join(os.path.dirname(__file__), "data", "exports")


def _ensure_export_dir():
    os.makedirs(EXPORT_DIR, exist_ok=True)


# ── Exports ────────────────────────────────────────────────────────────────────

def export_to_csv():
    header("Export to CSV")
    students = load_students()

    if not students:
        warn("No student records to export.")
        pause()
        return

    _ensure_export_dir()
    filename = f"students_export_{today().replace('-', '')}.csv"
    filepath = os.path.join(EXPORT_DIR, filename)

    fieldnames = ["student_id", "name", "age", "department", "semester",
                  "gpa", "grade", "attendance", "email", "phone",
                  "address", "enrolled_on", "updated_at"]

    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for s in students.values():
            row = {k: s.get(k, "") for k in fieldnames}
            row["grade"] = gpa_to_grade(s["gpa"])
            writer.writerow(row)

    success(f"Exported {len(students)} records to:")
    info(filepath)
    pause()


def export_to_json():
    header("Export to JSON")
    students = load_students()

    if not students:
        warn("No student records to export.")
        pause()
        return

    _ensure_export_dir()
    filename = f"students_export_{today().replace('-', '')}.json"
    filepath = os.path.join(EXPORT_DIR, filename)

    export_data = {
        "exported_at": timestamp(),
        "total_students": len(students),
        "students": list(students.values())
    }

    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(export_data, f, indent=2)

    success(f"Exported {len(students)} records to:")
    info(filepath)
    pause()


# ── Summary report ─────────────────────────────────────────────────────────────

def summary_report():
    header("Summary Report")
    students = load_students()

    if not students:
        warn("No student records found.")
        pause()
        return

    all_gpas = [s["gpa"] for s in students.values()]
    all_att  = [s["attendance"] for s in students.values()]

    avg_gpa = round(sum(all_gpas) / len(all_gpas), 2)
    avg_att = round(sum(all_att)  / len(all_att),  1)

    topper = max(students.values(), key=lambda s: s["gpa"])
    low_att = [s for s in students.values() if s["attendance"] < 75]

    dept_counts = {}
    for s in students.values():
        dept_counts[s["department"]] = dept_counts.get(s["department"], 0) + 1

    print(c("  ╔══════════════════════════════════════════╗", "cyan"))
    print(c("  ║         STUDENT MANAGEMENT SUMMARY       ║", "cyan", bold=True))
    print(c("  ╚══════════════════════════════════════════╝", "cyan"))
    print(f"\n  {c('Generated:', 'yellow')} {timestamp()}\n")

    divider("─", 50, "blue")
    lines = [
        ("Total Students",       len(students)),
        ("Average GPA",          f"{avg_gpa:.2f}  ({gpa_to_grade(avg_gpa)})"),
        ("Highest GPA",          f"{max(all_gpas):.2f}  – {topper['name']}"),
        ("Lowest GPA",           f"{min(all_gpas):.2f}"),
        ("Average Attendance",   f"{avg_att:.1f}%"),
        ("Low Attendance (<75%)",len(low_att)),
        ("Departments Active",   len(dept_counts)),
    ]
    for label, val in lines:
        print(f"  {c(label + ':', 'cyan'):<38} {c(str(val), 'white', bold=True)}")
    divider("─", 50, "blue")

    print(c("\n  Department Breakdown:\n", "cyan"))
    for dept, cnt in sorted(dept_counts.items(), key=lambda x: -x[1]):
        bar = "▪" * cnt
        print(f"  {dept:<28} {c(bar, 'blue')} {cnt}")

    pause()


# ── Report card ────────────────────────────────────────────────────────────────

def generate_report_card():
    header("Generate Report Card")
    students = load_students()

    sid = input(c("  Enter Student ID: ", "white")).strip().upper()
    if sid not in students:
        error(f"No student found with ID '{sid}'.")
        pause()
        return

    s = students[sid]
    _ensure_export_dir()
    filename = f"report_card_{sid}_{today().replace('-', '')}.txt"
    filepath = os.path.join(EXPORT_DIR, filename)

    grade = gpa_to_grade(s["gpa"])
    att_status = ("Excellent" if s["attendance"] >= 90
                  else "Good" if s["attendance"] >= 75
                  else "Average" if s["attendance"] >= 60
                  else "Low - Action Required")

    lines = [
        "=" * 55,
        "       SMART STUDENT MANAGEMENT SYSTEM",
        "              STUDENT REPORT CARD",
        "=" * 55,
        f"  Generated On  : {timestamp()}",
        "-" * 55,
        f"  Student ID    : {s['student_id']}",
        f"  Full Name     : {s['name']}",
        f"  Age           : {s['age']}",
        f"  Department    : {s['department']}",
        f"  Semester      : {s['semester']}",
        f"  Enrolled On   : {s['enrolled_on']}",
        "-" * 55,
        "  ACADEMIC PERFORMANCE",
        "-" * 55,
        f"  GPA           : {s['gpa']:.2f} / 4.00",
        f"  Grade         : {grade}",
        f"  Attendance    : {s['attendance']:.1f}%",
        f"  Att. Status   : {att_status}",
        "-" * 55,
        "  CONTACT INFORMATION",
        "-" * 55,
        f"  Email         : {s['email']}",
        f"  Phone         : {s['phone']}",
        f"  Address       : {s['address']}",
        "=" * 55,
        "  This is a system-generated report card.",
        "=" * 55,
    ]

    with open(filepath, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    # Also print to terminal
    print()
    for line in lines:
        print(c(f"  {line}", "cyan" if "=" in line or "-" in line else "white"))

    success(f"\n  Report card saved to:")
    info(filepath)
    pause()
