import csv
from config import STUDENT_FILE, BOOK_FILE, SUBJECTS


def load_students():
    """Loads all student records from the CSV file into a list of dictionaries."""
    try:
        with open(STUDENT_FILE, newline="", encoding="utf-8") as file:
            return list(csv.DictReader(file))
    except FileNotFoundError:
        print("Student data file not found.")
        return []


def save_students(students):
    """Saves the student list back to the CSV file with subject midsem fields."""
    fields = [
        "student_id", "name", "branch", "class", "year", "semester",
        "subjects", "attendance_percent"
    ]
    fields += [code + "_midsem50" for code in SUBJECTS]

    with open(STUDENT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(students)


def load_books():
    """Loads all library book records from the CSV file."""
    try:
        with open(BOOK_FILE, newline="", encoding="utf-8") as file:
            return list(csv.DictReader(file))
    except FileNotFoundError:
        save_books([])
        return []


def save_books(books):
    """Saves library book records back to the CSV file."""
    fields = ["student_id", "book_title", "issue_date", "return_date", "status"]

    with open(BOOK_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(books)


# --- IMPROVEMENT FOR PROBLEM 1 ---
def find_student(students, query):
    """
    Searches for a student by ID or Name.
    IMPROVEMENT: If duplicate names are found, it lists all matching students
    and directly prompts the user for their exact Student ID instead of returning None.
    """
    query = query.strip().lower()

    # Direct match by Student ID
    for student in students:
        if student["student_id"].strip().lower() == query:
            return student

    # Match by Full Name (case-insensitive)
    matches = [student for student in students if student["name"].strip().lower() == query]

    if len(matches) == 1:
        return matches[0]

    # Handle multiple students sharing the exact same name
    if len(matches) > 1:
        print(f"\n[!] Multiple students found with the name '{query.title()}':")
        for idx, m in enumerate(matches, 1):
            print(f"    {idx}. ID: {m['student_id']} | Branch: {m.get('branch', 'N/A')} | Class: {m.get('class', 'N/A')}")
        
        id_input = input("\nPlease enter your specific Student ID to access your profile: ").strip().lower()
        for student in matches:
            if student["student_id"].strip().lower() == id_input:
                return student
        print("The entered Student ID does not match any of the duplicate profiles.")

    return None


def get_subject_codes(student):
    """Parses semicolon-separated subject codes for a student."""
    codes = student.get("subjects", "").split(";")
    return [code.strip() for code in codes if code.strip() in SUBJECTS]
