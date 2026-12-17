from config import SUBJECTS, ATTENDANCE_LIMIT
from data_manager import save_students


def get_number(prompt, low, high):
    while True:
        try:
            value = float(input(prompt))
            if low <= value <= high:
                return value
            print(f"Enter a number from {low} to {high}.")
        except ValueError:
            print("Please enter a valid number.")


def get_subject_codes(student):
    codes = student.get("subjects", "").split(";")
    return [code.strip() for code in codes if code.strip() in SUBJECTS]


def show_profile(student):
    print("\n" + "=" * 58)
    print("MY STUDENT PROFILE")
    print("=" * 58)

    details = [
        ("Name", "name"),
        ("Student ID", "student_id"),
        ("Branch", "branch"),
        ("Class", "class"),
        ("Year", "year"),
        ("Semester", "semester")
    ]

    for label, key in details:
        print(f"{label}: {student.get(key, '')}")

    try:
        attendance = float(student.get("attendance_percent", 0) or 0)
    except ValueError:
        attendance = 0

    print(f"Overall attendance: {attendance:.1f}%")
    if attendance < ATTENDANCE_LIMIT:
        print("Low attendance, contact class teacher or respective faculties.")

    print("\nEnrolled subjects:")
    enrolled = get_subject_codes(student)

    for code in enrolled:
        subject = SUBJECTS[code]
        print(f"- {subject['name']} ({code}, {subject['credits']} credits)")

    if len(enrolled) < len(SUBJECTS):
        print("If your subject list is incorrect, choose Update my subjects.")


def update_subjects(student, students):
    print("\nAvailable subjects:")
    for code, info in SUBJECTS.items():
        print(f"{code}: {info['name']} ({info['credits']} credits)")

    print("Current subjects:", ", ".join(get_subject_codes(student)))
    answer = input("Enter all enrolled subject codes separated by commas: ").upper()
    selected = []

    for item in answer.split(","):
        code = item.strip()
        if code in SUBJECTS and code not in selected:
            selected.append(code)

    if not selected:
        print("No valid subject codes. Nothing changed.")
        return

    student["subjects"] = ";".join(selected)

    for index, record in enumerate(students):
        if record["student_id"].lower() == student["student_id"].lower():
            students[index] = student
            break

    save_students(students)
    print("Subject list updated in the local file. Confirm official changes with your teacher.")


def add_student(students):
    student_id = input("Student ID: ").strip()

    if not student_id or any(record["student_id"].lower() == student_id.lower() for record in students):
        print("ID is empty or already exists.")
        return

    name = input("Full name: ").strip()
    branch = input("Branch: ").strip()
    class_name = input("Class/section: ").strip()
    year = input("Year: ").strip()
    semester = input("Semester: ").strip()
    attendance = get_number("Overall attendance (0-100): ", 0, 100)

    print("Subject codes:", ", ".join(SUBJECTS))
    answer = input("Enrolled codes separated by commas: ").upper()
    selected = []

    for item in answer.split(","):
        code = item.strip()
        if code in SUBJECTS and code not in selected:
            selected.append(code)

    details_complete = all([name, branch, class_name, year, semester])
    if not details_complete or not selected:
        print("Missing details or no valid subjects. Record not added.")
        return

    new_student = {
        "student_id": student_id,
        "name": name,
        "branch": branch,
        "class": class_name,
        "year": year,
        "semester": semester,
        "subjects": ";".join(selected),
        "attendance_percent": str(attendance)
    }

    for code in SUBJECTS:
        new_student[code + "_midsem50"] = ""

    students.append(new_student)
    save_students(students)
    print("Basic details added to the local CSV. This is not an official college database.")
