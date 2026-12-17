from config import SUBJECTS


def show_class_averages(students, student):
    print("\nCLASS SUBJECT AVERAGES (MID-SEMESTER OUT OF 50)")
    print("Only averages are shown. Individual marks and names stay private.\n")

    enrolled_subjects = student.get("subjects", "").split(";")

    for code in enrolled_subjects:
        code = code.strip()
        if code not in SUBJECTS:
            continue

        marks = []
        for record in students:
            same_class = record.get("class", "").lower() == student.get("class", "").lower()
            same_semester = record.get("semester", "").lower() == student.get("semester", "").lower()
            raw_mark = record.get(code + "_midsem50", "")

            if same_class and same_semester and raw_mark != "":
                try:
                    mark = float(raw_mark)
                    if 0 <= mark <= 50:
                        marks.append(mark)
                except ValueError:
                    continue

        if marks:
            average = sum(marks) / len(marks)
            print(f"{SUBJECTS[code]['name']}: {average:.2f} / 50")
        else:
            print(f"{SUBJECTS[code]['name']}: No marks data found.")
