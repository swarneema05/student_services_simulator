from data_manager import load_students, find_student
from student_profile import show_profile, update_subjects, add_student
from sgpa_simulator import simulate_sgpa
from library_material import show_issued_material
from class_performance import show_class_averages
from incentives import estimate_incentives


def pause():
    input("\nPress Enter to continue...")



def search_help():
    """Help guidance displayed when searching for records at the Main Menu."""
    print("\nMAIN MENU / SEARCH HELP")
    print("1. If your record is not found, verify spelling or search directly using your Student ID.")
    print("2. In case of duplicate names, enter your exact Student ID when prompted.")
    print("3. New students can add basic details using Option 2 on the Main Menu.")


def dashboard_support():
    """Context-aware support displayed inside the student dashboard after logging in."""
    print("\nPROFILE & DATA SUPPORT")
    print("1. Official grades, attendance percentages, and credentials are managed by faculty.")
    print("2. If you find attendance or grade discrepancies, report them to your class teacher.")
    print("3. To update your local semester subject list, use Option 2 ('Update my enrolled subjects').")


def student_menu(student, students):
    while True:
        print("\n" + "=" * 50)
        print("MY STUDENT DASHBOARD")
        print("=" * 50)
        print("1. View my profile and subjects")
        print("2. Update my enrolled subjects")
        print("3. Simulate my estimated SGPA")
        print("4. View my issued material")
        print("5. View class subject averages")
        print("6. Estimate incentive points")
        print("7. Report Data Discrepancy / Profile Help")  # Renamed menu option for clarity
        print("8. Thank you / Log out")

        choice = input("Choose 1-8: ").strip()

        if choice == "1":
            show_profile(student)
        elif choice == "2":
            update_subjects(student, students)
        elif choice == "3":
            simulate_sgpa(student)
        elif choice == "4":
            show_issued_material(student)
        elif choice == "5":
            show_class_averages(students, student)
        elif choice == "6":
            estimate_incentives()
        elif choice == "7":
            dashboard_support()  # Updated context-specific help
        elif choice == "8":
            print("\nThank you for using Student Services. You are logged out.")
            break
        else:
            print("Choose a number from 1 to 8.")

        if choice != "8":
            pause()


def main():
    students = load_students()

    if not students:
        print("No student data is available.")
        return

    while True:
        print("\n" + "=" * 50)
        print("STUDENT SERVICES & ACADEMIC SIMULATOR")
        print("=" * 50)
        print("1. Find my profile")
        print("2. Add missing student details")
        print("3. Search Help")
        print("4. Thank you / Exit")

        choice = input("Choose 1-4: ").strip()

        if choice == "1":
            query = input("Enter student ID or exact full name: ").strip()
            student = find_student(students, query)

            if student:
                student_menu(student, students)
                students = load_students()
            else:
                print("Data not found, please consult with your respective class teacher.")
                search_help()
                answer = input("\nAdd your basic details to this demo file? (y/n): ")
                if answer.strip().lower() == "y":
                    add_student(students)
                    students = load_students()
        elif choice == "2":
            add_student(students)
            students = load_students()
        elif choice == "3":
            search_help()
        elif choice == "4":
            print("\nThank you for using Student Services & Academic Simulator!")
            break
        else:
            print("Please choose 1, 2, 3, or 4.")

        if choice != "4":
            pause()


if __name__ == "__main__":
    main()
