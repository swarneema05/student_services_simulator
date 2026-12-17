from datetime import date, datetime
from data_manager import load_books


def show_issued_material(student):
    """
    Displays library records for the logged-in student.
    IMPROVEMENT: Gives the user a choice to view either 'Currently Active Books' 
    or 'Complete Borrowing History' (including returned books).
    """
    all_books = load_books()
    user_books = [
        book for book in all_books 
        if book["student_id"].strip().lower() == student["student_id"].strip().lower()
    ]

    print("\n" + "=" * 50)
    print("MY LIBRARY MATERIAL DASHBOARD")
    print("=" * 50)
    print("1. View currently active issued books")
    print("2. View complete borrowing history")
    
    choice = input("Choose option (1-2): ").strip()

    if choice == "1":
        active_books = [b for b in user_books if b.get("status", "Active").strip().lower() == "active"]
        print("\n--- CURRENTLY ISSUED BOOKS ---")

        if not active_books:
            print("No active books are currently issued under your student ID.")
            return

        today = date.today()
        for book in active_books:
            print(f"\nBook Title : {book['book_title']}")
            print(f"Issued Date: {book['issue_date']}")
            print(f"Return Date: {book['return_date']}")

            try:
                return_date = datetime.strptime(book["return_date"], "%Y-%m-%d").date()
                days_left = (return_date - today).days

                if days_left < 0:
                    print(f"Status     : OVERDUE by {abs(days_left)} day(s).")
                elif days_left <= 3:
                    print(f"Status     : Due soon ({days_left} day(s) remaining).")
                else:
                    print(f"Status     : {days_left} day(s) remaining.")
            except ValueError:
                print("Status     : Check date format in records.")

    elif choice == "2":
        # Display full borrowing history
        print("\n--- COMPLETE BORROWING HISTORY ---")
        if not user_books:
            print("No library borrowing history found for your student ID.")
            return

        print(f"\n{'BOOK TITLE':30} {'ISSUE DATE':12} {'RETURN DATE':12} {'STATUS':10}")
        print("-" * 68)
        for book in user_books:
            status = book.get("status", "Active").capitalize()
            print(f"{book['book_title'][:30]:30} {book['issue_date']:12} {book['return_date']:12} {status:10}")

    else:
        print("Invalid option selected.")
