# Smart Student Management System

A professional, menu-driven terminal application for managing student records,
built in Python with JSON-based persistent storage.

---

## Project Structure

```
student_management_system/
├── main.py            # Entry point, all menus
├── auth.py            # Login, password management, user roles
├── students.py        # CRUD operations, search, sort, attendance
├── analytics.py       # GPA analytics, department stats, alerts
├── reports.py         # CSV/JSON export, report cards, summary
├── backup.py          # Backup and restore
├── utils.py           # Colors, table printer, validators, helpers
├── seed_data.py       # Populate 15 sample students (run once)
├── requirements.txt
├── README.md
└── data/
    ├── students.json      # Student records (auto-created)
    ├── users.json         # Admin accounts (auto-created)
    ├── exports/           # CSV/JSON exports and report cards
    └── backups/           # Timestamped backups
```

---

## Tech Stack

| Component       | Technology                  |
|-----------------|-----------------------------|
| Language        | Python 3.8+                 |
| Storage         | JSON (students.json)        |
| Terminal UI     | colorama (colored output)   |
| Modules used    | os, json, csv, re, hashlib, shutil, datetime |

---

## Features

### Student Record Management
- Add, update, delete, and view student records
- Each record stores: ID, name, age, department, semester, GPA, attendance, email, phone, address

### Search & Sort
- Search by student ID or name (partial match)
- Sort by GPA (asc/desc), name (A-Z / Z-A), or attendance

### Attendance Tracking
- Mark daily attendance (Present / Absent / Leave)
- Auto-recalculates attendance percentage from log
- View full attendance log per student
- Attendance alerts for students below 75%

### Analytics & Reports
- Top performer (highest GPA)
- Department-wise statistics (avg GPA, top GPA, avg attendance)
- Performance analytics with GPA distribution chart
- Semester-wise report
- Full summary report

### Export
- Export all records to CSV
- Export all records to JSON
- Generate individual report cards (saved as .txt)

### Backup & Restore
- Manual backup creation
- Auto-backup on every exit (keeps last 10)
- Restore from any backup (with pre-restore safety backup)

### Authentication
- SHA-256 hashed passwords
- Admin and viewer roles
- Admin: full access | Viewer: read-only (no add/update/delete/backup)
- Change password, add users, view user list

---

## Setup & Installation

### 1. Install dependencies

```bash
pip install colorama
```

Or use the requirements file:

```bash
pip install -r requirements.txt
```

### 2. Seed sample data (optional but recommended)

```bash
python seed_data.py
```

This loads 15 pre-built student records so you can explore all features immediately.

### 3. Run the application

```bash
python main.py
```

---

## Default Login

| Username | Password  | Role  |
|----------|-----------|-------|
| admin    | admin123  | admin |

> Change your password after first login via **Account Settings → Change Password**.

---

## Example Terminal Output

```
════════════════════════════════════════════════════════════════════════
              Smart Student Management System
                         Main Menu
════════════════════════════════════════════════════════════════════════

  Logged in as: admin  [ADMIN]

  [1] Student Records
  [2] Search & Sort
  [3] Attendance Management
  [4] Analytics & Reports
  [5] Export Data
  [6] Backup & Restore
  [7] Account Settings
  [0] Logout & Exit
```

```
  ┌──────────┬──────────────────────┬─────┬────────────────┬─────┬──────────────┬────────────┐
  │ID        │Name                  │Age  │Department      │Sem  │GPA           │Attendance  │
  ├──────────┼──────────────────────┼─────┼────────────────┼─────┼──────────────┼────────────┤
  │STU0001   │Arjun Sharma          │20   │Computer Scienc │4    │3.85 (A+)     │92.5%       │
  │STU0002   │Priya Nair            │21   │Information Tec │5    │3.72 (A+)     │88.0%       │
  │STU0008   │Meera Krishnan        │22   │Mathematics     │6    │3.90 (A+)     │97.0%       │
  └──────────┴──────────────────────┴─────┴────────────────┴─────┴──────────────┴────────────┘
```

---

## Student ID Format

IDs must follow the format `STU` followed by 4 digits:
- Valid: `STU0001`, `STU0042`, `STU9999`
- Invalid: `S001`, `STUDENT1`, `1234`

---

## Data Storage

All data is stored in `data/students.json`. The file is created automatically
on first run. Exports go to `data/exports/` and backups to `data/backups/`.

---

## Future Improvements

1. **Web interface** – Flask or FastAPI frontend for browser-based access
2. **Database backend** – Migrate from JSON to SQLite or PostgreSQL for scale
3. **Email notifications** – Auto-email attendance alerts to students
4. **Grade prediction** – ML model to predict final GPA from mid-term marks
5. **Bulk import** – Upload students via CSV file
6. **Multi-semester history** – Track GPA progression across semesters
7. **Fee management** – Add fee payment tracking per student
8. **Parent portal** – Read-only view for parents to check their child's record
9. **PDF report cards** – Use `reportlab` to generate styled PDF report cards
10. **Audit log** – Track every change with who made it and when

---

## Code Style Notes

- Modular: each concern lives in its own file
- No global state: data is loaded/saved per operation
- Validation on every user input (ID format, email, phone, ranges)
- Graceful error handling throughout
- Colorama is optional – the system works without it (plain text fallback)
