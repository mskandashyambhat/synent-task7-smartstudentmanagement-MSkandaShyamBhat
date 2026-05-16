"""
Analytics: department stats, toppers, performance trends, attendance alerts.
"""

from utils import (header, info, warn, c, divider, pause, print_table,
                   gpa_to_grade, attendance_label)
from students import load_students


# ── Helpers ────────────────────────────────────────────────────────────────────

def _avg(values):
    return round(sum(values) / len(values), 2) if values else 0.0


# ── Features ───────────────────────────────────────────────────────────────────

def show_topper():
    header("Top Performer")
    students = load_students()

    if not students:
        warn("No student records found.")
        pause()
        return

    topper = max(students.values(), key=lambda s: s["gpa"])
    print(c("\n  🏆  Highest GPA Student\n", "yellow", bold=True))
    divider("─", 50, "cyan")
    fields = [
        ("Student ID",  topper["student_id"]),
        ("Name",        topper["name"]),
        ("Department",  topper["department"]),
        ("Semester",    topper["semester"]),
        ("GPA",         f"{topper['gpa']:.2f}  ({gpa_to_grade(topper['gpa'])})"),
        ("Attendance",  f"{topper['attendance']:.1f}%"),
    ]
    for label, val in fields:
        print(f"  {c(label + ':', 'cyan', bold=True):<30} {val}")
    divider("─", 50, "cyan")
    pause()


def department_statistics():
    header("Department-wise Statistics")
    students = load_students()

    if not students:
        warn("No student records found.")
        pause()
        return

    dept_data = {}
    for s in students.values():
        dept = s["department"]
        if dept not in dept_data:
            dept_data[dept] = {"gpas": [], "attendances": [], "count": 0}
        dept_data[dept]["gpas"].append(s["gpa"])
        dept_data[dept]["attendances"].append(s["attendance"])
        dept_data[dept]["count"] += 1

    rows = []
    for dept, data in sorted(dept_data.items()):
        avg_gpa  = _avg(data["gpas"])
        avg_att  = _avg(data["attendances"])
        top_gpa  = max(data["gpas"])
        rows.append([
            dept[:20],
            data["count"],
            f"{avg_gpa:.2f}",
            f"{top_gpa:.2f}",
            f"{avg_att:.1f}%",
        ])

    print_table(
        ["Department", "Students", "Avg GPA", "Top GPA", "Avg Attend."],
        rows,
        col_widths=[22, 10, 10, 10, 13]
    )
    pause()


def performance_analytics():
    header("Performance Analytics")
    students = load_students()

    if not students:
        warn("No student records found.")
        pause()
        return

    all_gpas = [s["gpa"] for s in students.values()]
    all_att  = [s["attendance"] for s in students.values()]

    # GPA distribution buckets
    buckets = {"A+ (3.7-4.0)": 0, "A (3.0-3.69)": 0, "B (2.0-2.99)": 0,
               "C (1.0-1.99)": 0, "F (<1.0)": 0}
    for g in all_gpas:
        if g >= 3.7:   buckets["A+ (3.7-4.0)"] += 1
        elif g >= 3.0: buckets["A (3.0-3.69)"]  += 1
        elif g >= 2.0: buckets["B (2.0-2.99)"]  += 1
        elif g >= 1.0: buckets["C (1.0-1.99)"]  += 1
        else:          buckets["F (<1.0)"]       += 1

    total = len(students)

    print(c("\n  Overall Statistics\n", "cyan", bold=True))
    divider("─", 50, "blue")
    stats = [
        ("Total Students",    total),
        ("Average GPA",       f"{_avg(all_gpas):.2f}"),
        ("Highest GPA",       f"{max(all_gpas):.2f}"),
        ("Lowest GPA",        f"{min(all_gpas):.2f}"),
        ("Avg Attendance",    f"{_avg(all_att):.1f}%"),
        ("Highest Attendance",f"{max(all_att):.1f}%"),
        ("Lowest Attendance", f"{min(all_att):.1f}%"),
    ]
    for label, val in stats:
        print(f"  {c(label + ':', 'cyan'):<35} {c(str(val), 'white', bold=True)}")
    divider("─", 50, "blue")

    print(c("\n  GPA Distribution\n", "cyan", bold=True))
    for grade, count in buckets.items():
        bar_len = int((count / total) * 30) if total else 0
        bar = "█" * bar_len
        pct = (count / total * 100) if total else 0
        color = "green" if "A" in grade else ("yellow" if "B" in grade else "red")
        print(f"  {grade:<18} {c(bar, color):<35} {count:>3} ({pct:.0f}%)")

    pause()


def attendance_alerts():
    header("Attendance Alerts")
    students = load_students()

    if not students:
        warn("No student records found.")
        pause()
        return

    low = [s for s in students.values() if s["attendance"] < 75]

    if not low:
        from utils import success
        from utils import success as suc
        suc("All students have attendance above 75%. Great!")
        pause()
        return

    warn(f"{len(low)} student(s) have attendance below 75%:\n")
    rows = [[s["student_id"], s["name"], s["department"][:14],
             f"{s['attendance']:.1f}%",
             "CRITICAL" if s["attendance"] < 60 else "WARNING"]
            for s in sorted(low, key=lambda x: x["attendance"])]

    print_table(
        ["ID", "Name", "Department", "Attendance", "Alert"],
        rows,
        col_widths=[10, 22, 16, 12, 10]
    )
    pause()


def semester_wise_report():
    header("Semester-wise Report")
    students = load_students()

    if not students:
        warn("No student records found.")
        pause()
        return

    sem_data = {}
    for s in students.values():
        sem = s["semester"]
        if sem not in sem_data:
            sem_data[sem] = {"gpas": [], "count": 0}
        sem_data[sem]["gpas"].append(s["gpa"])
        sem_data[sem]["count"] += 1

    rows = []
    for sem in sorted(sem_data.keys()):
        data = sem_data[sem]
        avg_gpa = _avg(data["gpas"])
        rows.append([f"Semester {sem}", data["count"],
                     f"{avg_gpa:.2f}", gpa_to_grade(avg_gpa)])

    print_table(
        ["Semester", "Students", "Avg GPA", "Grade"],
        rows,
        col_widths=[14, 10, 10, 8]
    )
    pause()
