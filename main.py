
import csv
import os


# Study Session Class
class StudySession:
    def __init__(self, day, subject, minutes):
        self.day = day
        self.subject = subject
        self.minutes = minutes

    def __str__(self):
        return f"Day: {self.day}, Subject: {self.subject}, Minutes: {self.minutes}"


# Add a new study session
def add_session():
    print("\n--- Add Study Session ---")

    try:
        day = int(input("Enter day (1-7): "))

        if day < 1 or day > 7:
            print("Invalid day! Enter a number between 1 and 7.")
            return

        subject = input("Enter subject: ").strip()

        if not subject:
            print("Subject cannot be empty!")
            return

        minutes = int(input("Enter minutes studied: "))

        if minutes <= 0:
            print("Minutes must be positive!")
            return

        session = StudySession(day, subject, minutes)

        file_exists = os.path.exists("study_log.csv")
        write_header = not file_exists or os.path.getsize("study_log.csv") == 0

        with open("study_log.csv", "a", newline="") as file:
            writer = csv.writer(file)

            if write_header:
                writer.writerow(["day", "subject", "minutes"])

            writer.writerow([session.day, session.subject, session.minutes])

        print("Study session saved successfully!")

    except ValueError:
        print("Invalid input! Day and minutes must be whole numbers.")


# Display all saved study sessions
def view_sessions():
    print("\n--- View All Sessions ---")

    if not os.path.exists("study_log.csv"):
        print("No study records found.")
        return

    with open("study_log.csv", "r", newline="") as file:
        reader = csv.DictReader(file)

        records_found = False

        for row in reader:
            records_found = True
            print(
                f"Day: {row['day']}, "
                f"Subject: {row['subject']}, "
                f"Minutes: {row['minutes']}"
            )

        if not records_found:
            print("No study records found.")


# Study summary (to be implemented in Phase 3)
def show_summary():
    print("\n--- Study Summary ---")


# Display charts (to be implemented in Phase 4)
def display_charts():
    print("\n--- Display Charts ---")


# Main menu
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

