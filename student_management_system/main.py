"""
Smart Student Management System
Entry point – menu-driven terminal interface.
"""

import sys
import os

# Make sure sibling modules are importable when running from any directory
sys.path.insert(0, os.path.dirname(__file__))

from utils import (header, clear, c, divider, pause, prompt_choice,
                   info, warn, success, error)
import auth
import students as stu
import analytics as ana
import reports as rep
import backup as bkp


# ── Sub-menus ──────────────────────────────────────────────────────────────────

def menu_student_records(role):
    while True:
        header("Student Records")
        choices = [
            ("1", "Add New Student"),
            ("2", "Update Student"),
            ("3", "Delete Student"),
            ("4", "View All Students"),
            ("5", "View Student Detail"),
            ("0", "Back"),
        ]
        # Restrict write operations for viewer role
        if role == "viewer":
            choices = [c for c in choices if c[0] not in ("1", "2", "3")]

        choice = prompt_choice("Select option", choices)
        if choice == "0": break
        elif choice == "1": stu.add_student()
        elif choice == "2": stu.update_student()
        elif choice == "3": stu.delete_student()
        elif choice == "4": stu.view_all_students()
        elif choice == "5": stu.view_student_detail()


def menu_search_sort():
    while True:
        header("Search & Sort")
        choice = prompt_choice("Select option", [
            ("1", "Search by ID or Name"),
            ("2", "Sort Students"),
            ("0", "Back"),
        ])
        if choice == "0": break
        elif choice == "1": stu.search_students()
        elif choice == "2": stu.sort_students()


def menu_attendance(role):
    while True:
        header("Attendance Management")
        choices = [
            ("1", "Mark Attendance"),
            ("2", "View Attendance Log"),
            ("3", "Attendance Alerts"),
            ("0", "Back"),
        ]
        if role == "viewer":
            choices = [c for c in choices if c[0] != "1"]

        choice = prompt_choice("Select option", choices)
        if choice == "0": break
        elif choice == "1": stu.mark_attendance()
        elif choice == "2": stu.view_attendance_log()
        elif choice == "3": ana.attendance_alerts()


def menu_analytics():
    while True:
        header("Analytics & Reports")
        choice = prompt_choice("Select option", [
            ("1", "Top Performer (Highest GPA)"),
            ("2", "Department-wise Statistics"),
            ("3", "Performance Analytics"),
            ("4", "Semester-wise Report"),
            ("5", "Summary Report"),
            ("0", "Back"),
        ])
        if choice == "0": break
        elif choice == "1": ana.show_topper()
        elif choice == "2": ana.department_statistics()
        elif choice == "3": ana.performance_analytics()
        elif choice == "4": ana.semester_wise_report()
        elif choice == "5": rep.summary_report()


def menu_export():
    while True:
        header("Export Data")
        choice = prompt_choice("Select option", [
            ("1", "Export to CSV"),
            ("2", "Export to JSON"),
            ("3", "Generate Report Card"),
            ("0", "Back"),
        ])
        if choice == "0": break
        elif choice == "1": rep.export_to_csv()
        elif choice == "2": rep.export_to_json()
        elif choice == "3": rep.generate_report_card()


def menu_backup(role):
    if role != "admin":
        error("Backup & Restore is restricted to admins.")
        pause()
        return

    while True:
        header("Backup & Restore")
        choice = prompt_choice("Select option", [
            ("1", "Create Backup"),
            ("2", "View Backups"),
            ("3", "Restore from Backup"),
            ("0", "Back"),
        ])
        if choice == "0": break
        elif choice == "1": bkp.create_backup()
        elif choice == "2": bkp.view_backups()
        elif choice == "3": bkp.restore_backup()


def menu_account(current_user, role):
    while True:
        header("Account Settings")
        choices = [
            ("1", "Change Password"),
            ("2", "View All Users"),
        ]
        if role == "admin":
            choices.append(("3", "Add New User"))
        choices.append(("0", "Back"))

        choice = prompt_choice("Select option", choices)
        if choice == "0": break
        elif choice == "1": auth.change_password(current_user)
        elif choice == "2": auth.list_users(current_user)
        elif choice == "3" and role == "admin": auth.add_user(current_user)


# ── Main menu ──────────────────────────────────────────────────────────────────

def main_menu(current_user, role):
    while True:
        header("Main Menu")
        role_label = c(f"[{role.upper()}]", "green" if role == "admin" else "yellow")
        print(f"  Logged in as: {c(current_user, 'cyan', bold=True)}  {role_label}\n")

        choice = prompt_choice("Select option", [
            ("1", "Student Records"),
            ("2", "Search & Sort"),
            ("3", "Attendance Management"),
            ("4", "Analytics & Reports"),
            ("5", "Export Data"),
            ("6", "Backup & Restore"),
            ("7", "Account Settings"),
            ("0", "Logout & Exit"),
        ])

        if choice == "0":
            bkp.auto_backup()
            clear()
            print(c("\n  Auto-backup created. Goodbye!\n", "cyan"))
            sys.exit(0)
        elif choice == "1": menu_student_records(role)
        elif choice == "2": menu_search_sort()
        elif choice == "3": menu_attendance(role)
        elif choice == "4": menu_analytics()
        elif choice == "5": menu_export()
        elif choice == "6": menu_backup(role)
        elif choice == "7": menu_account(current_user, role)


# ── Entry point ────────────────────────────────────────────────────────────────

def main():
    clear()
    # Splash screen
    print(c("""
  ╔══════════════════════════════════════════════════════════════════════╗
  ║                                                                      ║
  ║          SMART STUDENT MANAGEMENT SYSTEM  v1.0                       ║
  ║          Python  |  JSON Storage  |  Terminal UI                     ║
  ║                                                                      ║
  ╚══════════════════════════════════════════════════════════════════════╝
""", "cyan", bold=True))

    user = auth.login()
    if user is None:
        sys.exit(1)

    role = auth.get_role(user)
    main_menu(user, role)


if __name__ == "__main__":
    main()
