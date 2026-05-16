"""
Seed script – populates students.json with 15 sample students.
Run once: python seed_data.py
"""

import json
import os

DATA_FILE = os.path.join(os.path.dirname(__file__), "data", "students.json")

SAMPLE_STUDENTS = {
    "STU0001": {
        "student_id": "STU0001", "name": "Arjun Sharma", "age": 20,
        "department": "Computer Science", "semester": 4,
        "gpa": 3.85, "attendance": 92.5,
        "email": "arjun.sharma@example.com", "phone": "+91-9876543210",
        "address": "12 MG Road, Bangalore, Karnataka",
        "enrolled_on": "2023-07-15", "updated_at": "2024-01-10 09:00:00",
        "attendance_log": [
            {"date": "2024-01-08", "status": "P"},
            {"date": "2024-01-09", "status": "P"},
            {"date": "2024-01-10", "status": "P"},
        ]
    },
    "STU0002": {
        "student_id": "STU0002", "name": "Priya Nair", "age": 21,
        "department": "Information Technology", "semester": 5,
        "gpa": 3.72, "attendance": 88.0,
        "email": "priya.nair@example.com", "phone": "+91-9123456789",
        "address": "45 Anna Salai, Chennai, Tamil Nadu",
        "enrolled_on": "2022-07-20", "updated_at": "2024-01-10 09:05:00",
        "attendance_log": [
            {"date": "2024-01-08", "status": "P"},
            {"date": "2024-01-09", "status": "A"},
            {"date": "2024-01-10", "status": "P"},
        ]
    },
    "STU0003": {
        "student_id": "STU0003", "name": "Rahul Verma", "age": 22,
        "department": "Electronics", "semester": 6,
        "gpa": 2.95, "attendance": 71.0,
        "email": "rahul.verma@example.com", "phone": "+91-9988776655",
        "address": "78 Connaught Place, New Delhi",
        "enrolled_on": "2021-07-18", "updated_at": "2024-01-10 09:10:00",
        "attendance_log": [
            {"date": "2024-01-08", "status": "A"},
            {"date": "2024-01-09", "status": "P"},
            {"date": "2024-01-10", "status": "A"},
        ]
    },
    "STU0004": {
        "student_id": "STU0004", "name": "Sneha Patel", "age": 19,
        "department": "Computer Science", "semester": 2,
        "gpa": 3.60, "attendance": 95.0,
        "email": "sneha.patel@example.com", "phone": "+91-9765432109",
        "address": "23 CG Road, Ahmedabad, Gujarat",
        "enrolled_on": "2024-01-10", "updated_at": "2024-01-10 09:15:00",
        "attendance_log": [
            {"date": "2024-01-08", "status": "P"},
            {"date": "2024-01-09", "status": "P"},
            {"date": "2024-01-10", "status": "P"},
        ]
    },
    "STU0005": {
        "student_id": "STU0005", "name": "Karan Mehta", "age": 23,
        "department": "Mechanical", "semester": 7,
        "gpa": 2.40, "attendance": 65.5,
        "email": "karan.mehta@example.com", "phone": "+91-9654321098",
        "address": "56 FC Road, Pune, Maharashtra",
        "enrolled_on": "2020-07-22", "updated_at": "2024-01-10 09:20:00",
        "attendance_log": [
            {"date": "2024-01-08", "status": "A"},
            {"date": "2024-01-09", "status": "A"},
            {"date": "2024-01-10", "status": "P"},
        ]
    },
    "STU0006": {
        "student_id": "STU0006", "name": "Ananya Reddy", "age": 20,
        "department": "Business Administration", "semester": 3,
        "gpa": 3.45, "attendance": 82.0,
        "email": "ananya.reddy@example.com", "phone": "+91-9543210987",
        "address": "89 Jubilee Hills, Hyderabad, Telangana",
        "enrolled_on": "2023-01-15", "updated_at": "2024-01-10 09:25:00",
        "attendance_log": [
            {"date": "2024-01-08", "status": "P"},
            {"date": "2024-01-09", "status": "P"},
            {"date": "2024-01-10", "status": "L"},
        ]
    },
    "STU0007": {
        "student_id": "STU0007", "name": "Vikram Singh", "age": 21,
        "department": "Civil", "semester": 5,
        "gpa": 3.10, "attendance": 78.5,
        "email": "vikram.singh@example.com", "phone": "+91-9432109876",
        "address": "34 Mall Road, Shimla, Himachal Pradesh",
        "enrolled_on": "2022-07-25", "updated_at": "2024-01-10 09:30:00",
        "attendance_log": [
            {"date": "2024-01-08", "status": "P"},
            {"date": "2024-01-09", "status": "P"},
            {"date": "2024-01-10", "status": "A"},
        ]
    },
    "STU0008": {
        "student_id": "STU0008", "name": "Meera Krishnan", "age": 22,
        "department": "Mathematics", "semester": 6,
        "gpa": 3.90, "attendance": 97.0,
        "email": "meera.krishnan@example.com", "phone": "+91-9321098765",
        "address": "67 Residency Road, Trivandrum, Kerala",
        "enrolled_on": "2021-07-20", "updated_at": "2024-01-10 09:35:00",
        "attendance_log": [
            {"date": "2024-01-08", "status": "P"},
            {"date": "2024-01-09", "status": "P"},
            {"date": "2024-01-10", "status": "P"},
        ]
    },
    "STU0009": {
        "student_id": "STU0009", "name": "Rohan Gupta", "age": 20,
        "department": "Information Technology", "semester": 4,
        "gpa": 2.75, "attendance": 58.0,
        "email": "rohan.gupta@example.com", "phone": "+91-9210987654",
        "address": "12 Park Street, Kolkata, West Bengal",
        "enrolled_on": "2023-07-18", "updated_at": "2024-01-10 09:40:00",
        "attendance_log": [
            {"date": "2024-01-08", "status": "A"},
            {"date": "2024-01-09", "status": "A"},
            {"date": "2024-01-10", "status": "A"},
        ]
    },
    "STU0010": {
        "student_id": "STU0010", "name": "Divya Iyer", "age": 19,
        "department": "Computer Science", "semester": 1,
        "gpa": 3.55, "attendance": 90.0,
        "email": "divya.iyer@example.com", "phone": "+91-9109876543",
        "address": "45 T Nagar, Chennai, Tamil Nadu",
        "enrolled_on": "2024-07-10", "updated_at": "2024-01-10 09:45:00",
        "attendance_log": [
            {"date": "2024-01-08", "status": "P"},
            {"date": "2024-01-09", "status": "P"},
            {"date": "2024-01-10", "status": "P"},
        ]
    },
    "STU0011": {
        "student_id": "STU0011", "name": "Aditya Kumar", "age": 23,
        "department": "Mechanical", "semester": 8,
        "gpa": 3.20, "attendance": 74.0,
        "email": "aditya.kumar@example.com", "phone": "+91-9098765432",
        "address": "78 Boring Road, Patna, Bihar",
        "enrolled_on": "2020-07-15", "updated_at": "2024-01-10 09:50:00",
        "attendance_log": [
            {"date": "2024-01-08", "status": "P"},
            {"date": "2024-01-09", "status": "A"},
            {"date": "2024-01-10", "status": "P"},
        ]
    },
    "STU0012": {
        "student_id": "STU0012", "name": "Pooja Desai", "age": 21,
        "department": "Business Administration", "semester": 4,
        "gpa": 3.80, "attendance": 86.5,
        "email": "pooja.desai@example.com", "phone": "+91-8987654321",
        "address": "23 Linking Road, Mumbai, Maharashtra",
        "enrolled_on": "2023-01-20", "updated_at": "2024-01-10 09:55:00",
        "attendance_log": [
            {"date": "2024-01-08", "status": "P"},
            {"date": "2024-01-09", "status": "P"},
            {"date": "2024-01-10", "status": "P"},
        ]
    },
    "STU0013": {
        "student_id": "STU0013", "name": "Nikhil Joshi", "age": 22,
        "department": "Electronics", "semester": 5,
        "gpa": 2.20, "attendance": 55.0,
        "email": "nikhil.joshi@example.com", "phone": "+91-8876543210",
        "address": "56 Laxmi Nagar, Nagpur, Maharashtra",
        "enrolled_on": "2022-07-22", "updated_at": "2024-01-10 10:00:00",
        "attendance_log": [
            {"date": "2024-01-08", "status": "A"},
            {"date": "2024-01-09", "status": "A"},
            {"date": "2024-01-10", "status": "A"},
        ]
    },
    "STU0014": {
        "student_id": "STU0014", "name": "Kavya Menon", "age": 20,
        "department": "Mathematics", "semester": 3,
        "gpa": 3.65, "attendance": 91.0,
        "email": "kavya.menon@example.com", "phone": "+91-8765432109",
        "address": "89 MG Road, Kochi, Kerala",
        "enrolled_on": "2023-07-12", "updated_at": "2024-01-10 10:05:00",
        "attendance_log": [
            {"date": "2024-01-08", "status": "P"},
            {"date": "2024-01-09", "status": "P"},
            {"date": "2024-01-10", "status": "P"},
        ]
    },
    "STU0015": {
        "student_id": "STU0015", "name": "Siddharth Rao", "age": 21,
        "department": "Civil", "semester": 4,
        "gpa": 2.90, "attendance": 69.5,
        "email": "siddharth.rao@example.com", "phone": "+91-8654321098",
        "address": "34 Rajaji Nagar, Bangalore, Karnataka",
        "enrolled_on": "2023-01-18", "updated_at": "2024-01-10 10:10:00",
        "attendance_log": [
            {"date": "2024-01-08", "status": "A"},
            {"date": "2024-01-09", "status": "P"},
            {"date": "2024-01-10", "status": "A"},
        ]
    },
}


def seed():
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)

    if os.path.exists(DATA_FILE):
        overwrite = input("students.json already exists. Overwrite? (y/n): ").strip().lower()
        if overwrite != "y":
            print("Seed cancelled.")
            return

    with open(DATA_FILE, "w") as f:
        json.dump(SAMPLE_STUDENTS, f, indent=2)

    print(f"✔  Seeded {len(SAMPLE_STUDENTS)} sample students into {DATA_FILE}")


if __name__ == "__main__":
    seed()
