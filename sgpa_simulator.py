from config import SUBJECTS
from data_manager import get_subject_codes


def grade_point(percentage):
    if percentage >= 91:
        return 10
    elif percentage >= 81:
        return 9
    elif percentage >= 71:
        return 8
    elif percentage >= 61:
        return 7
    elif percentage >= 51:
        return 6
    elif percentage >= 41:
        return 5
    elif percentage >= 31:
        return 4
    else:
        return 0


def grade_name(point):
    grades = {
        10: "AA",
        9: "AB",
        8: "BB",
        7: "BC",
        6: "CC",
        5: "CD",
        4: "DD",
        0: "F"
    }
    return grades.get(point, "F")


def get_number(prompt, low, high):
    while True:
        try:
            value = float(input(prompt))
            if low <= value <= high:
                return value
            print(f"Enter a number from {low} to {high}.")
        except ValueError:
            print("Please enter a valid number.")


def simulate_sgpa(student):
    enrolled = get_subject_codes(student)

    if not enrolled:
        print("No subjects found. Update your enrolment first.")
        return

    print("\nEXPECTED MARKS AND SGPA SIMULATOR")
    print("Enter expected final marks using each subject's total maximum marks.")
    print("Your entries are temporary and will not be saved.")

    results = []
    total_grade_points = 0
    total_credits = 0
    possible_fails = []

    for code in enrolled:
        subject = SUBJECTS[code]
        maximum = subject["max_marks"]
        prompt = subject["name"] + f" (out of {maximum}): "
        marks = get_number(prompt, 0, maximum)

        percentage = marks / maximum * 100
        point = grade_point(percentage)
        credit = subject["credits"]
        grade = grade_name(point)

        total_grade_points += point * credit
        total_credits += credit
        results.append((subject["name"], marks, maximum, grade, point, credit))

        if point == 0:
            possible_fails.append(subject["name"])

    if total_credits > 0:
        sgpa = total_grade_points / total_credits
    else:
        sgpa = 0

    print("\n" + "-" * 64)
    print(f"{'SUBJECT':32} {'MARKS':>10} {'GRADE':>7} {'GP':>4} {'CR':>4}")
    print("-" * 64)

    for name, marks, maximum, grade, point, credit in results:
        mark_text = f"{marks:.1f}/{maximum}"
        print(f"{name[:32]:32} {mark_text:>10} {grade:>7} {point:>4} {credit:>4}")

    print("-" * 64)
    print(f"Your approximate SGPA: {sgpa:.2f} / 10")

    if possible_fails:
        print("Possible backlog under this estimate: " + ", ".join(possible_fails))
    else:
        print("No possible backlog under this estimate.")

    print("This is an estimate. Official relative grading may give a different result.")
