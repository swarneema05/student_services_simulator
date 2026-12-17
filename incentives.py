def get_number(prompt, low, high):
    """Helper function to validate numeric inputs within a specified range."""
    while True:
        try:
            number = float(input(prompt))
            if low <= number <= high:
                return number
            print(f"Enter a number from {low} to {high}.")
        except ValueError:
            print("Please enter a valid number.")


def display_activity_menu():
    """Displays available activity options and returns chosen activity title and points."""
    print("\nSELECT AN ELIGIBLE ACTIVITY:")
    print("1. Certificate course (30+ hours) - 80 pts")
    print("2. Certificate course (20+ hours) - 60 pts")
    print("3. Research or innovation competition winner - 80 pts")
    print("4. Participation in a reputed competition - 60 pts")
    print("5. Department society office bearer - 40 pts")
    print("6. Intercollege competition participation - 60 pts")
    print("7. Intercollege competition winner - 80 pts")
    print("8. SRC team member - 80 pts")
    print("9. National-level competition participation - 100 pts")
    print("10. Other activity (enter custom title and points)")

    options = {
        "1": ("Certificate course (30+ hours)", 80),
        "2": ("Certificate course (20+ hours)", 60),
        "3": ("Research or innovation competition winner", 80),
        "4": ("Reputed competition participation", 60),
        "5": ("Department society office bearer", 40),
        "6": ("Intercollege competition participation", 60),
        "7": ("Intercollege competition winner", 80),
        "8": ("SRC team member", 80),
        "9": ("National-level competition participation", 100)
    }

    choice = input("Choose choice (1-10): ").strip()

    if choice in options:
        return options[choice]
    elif choice == "10":
        activity_name = input("Enter activity name: ").strip()
        if not activity_name:
            activity_name = "Other activity"
        pts = get_number("Enter points (0-100): ", 0, 100)
        return (activity_name, pts)
    else:
        print("Invalid choice.")
        return None


def estimate_incentives():
    """
    Estimates total semester incentive points.
    IMPROVEMENT: Displays the activity menu for every added item, maintains an 
    itemized list of participating activities, and prints a summary before capping at 100.
    """
    print("\nSEMESTER INCENTIVE ESTIMATOR")
    selected_activities = []

    # Activity selection
    first_item = display_activity_menu()
    if first_item:
        selected_activities.append(first_item)

    # Loop to add multiple activities
    while True:
        if not selected_activities:
            break

        answer = input("\nAdd another eligible activity? (y/n): ").strip().lower()
        if answer != "y":
            break

        next_item = display_activity_menu()
        if next_item:
            selected_activities.append(next_item)

    if not selected_activities:
        print("No activities selected.")
        return

    # Items summary
    print("\n" + "=" * 55)
    print("PARTICIPATED INCENTIVE ACTIVITIES")
    print("=" * 55)
    total_points = 0
    for index, (title, pts) in enumerate(selected_activities, start=1):
        print(f"{index}. {title} : {pts} pts")
        total_points += pts

    print("-" * 55)
    print(f"Total points earned before cap : {total_points}")
    final_points = min(total_points, 100)
    print(f"Estimated incentive points     : {final_points} / 100")

    if total_points > 100:
        print("Note: The combined semester incentive total is capped at 100.")

    print("\nIncentives are separate from SGPA and require official departmental verification.")
