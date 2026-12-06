
class StudySession:
    def __init__(self, day, subject, minutes):
        self.day = day
        self.subject = subject
        self.minutes = minutes

    def __str__(self):
        return f"Day: {self.day}, Subject: {self.subject}, Minutes: {self.minutes}"

def add_session():
    print("\n--- Add Study Session ---")


def view_sessions():
    print("\n--- View All Sessions ---")


def show_summary():
    print("\n--- Study Summary ---")


def display_charts():
    print("\n--- Display Charts ---")


def main():
    while True:
        print("\n========== WEEKLY STUDY TIME TRACKER ==========")
        print("1. Add Study Session")
        print("2. View All Sessions")
        print("3. Show Study Summary")
        print("4. Display Charts")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_session()
        elif choice == "2":
            view_sessions()
        elif choice == "3":
            show_summary()
        elif choice == "4":
            display_charts()
        elif choice == "5":
            print("Thank you for using Weekly Study Time Tracker!")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()
