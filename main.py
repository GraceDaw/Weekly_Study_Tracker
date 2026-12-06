
import csv
import os
import numpy as np
import pandas as pd
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt


CSV_FILE = "study_log.csv"
CHART_DIR = "charts"

DAYS = {
    1: "Monday",
    2: "Tuesday",
    3: "Wednesday",
    4: "Thursday",
    5: "Friday",
    6: "Saturday",
    7: "Sunday"
}


# Study Session Class
class StudySession:
    def __init__(self, day, subject, minutes):
        self.day = day
        self.subject = subject
        self.minutes = minutes

    def __str__(self):
        return f"{DAYS[self.day]} - {self.subject} - {self.minutes} minutes"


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
            print("Minutes must be a positive whole number!")
            return

        session = StudySession(day, subject, minutes)

        file_exists = os.path.exists(CSV_FILE)
        write_header = (
            not file_exists or os.path.getsize(CSV_FILE) == 0
        )

        with open(CSV_FILE, "a", newline="") as file:
            writer = csv.writer(file)

            if write_header:
                writer.writerow(["day", "subject", "minutes"])

            writer.writerow([
                session.day,
                session.subject,
                session.minutes
            ])

        print("Study session saved successfully!")

    except ValueError:
        print("Invalid input! Day and minutes must be whole numbers.")

    except OSError as error:
        print(f"File error: {error}")


# View all saved sessions
def view_sessions():
    print("\n--- View All Sessions ---")

    try:
        with open(CSV_FILE, "r", newline="") as file:
            reader = csv.DictReader(file)

            records_found = False

            for row in reader:
                records_found = True
                day = int(row["day"])

                print(
                    f"Day: {DAYS[day]}, "
                    f"Subject: {row['subject']}, "
                    f"Minutes: {row['minutes']}"
                )

            if not records_found:
                print("No study records found.")

    except FileNotFoundError:
        print("Error: study_log.csv file not found.")

    except (ValueError, KeyError) as error:
        print(f"Invalid CSV data: {error}")

    except OSError as error:
        print(f"File error: {error}")


# Read and validate study data
def load_data():
    df = pd.read_csv(CSV_FILE)

    required_columns = {"day", "subject", "minutes"}

    if not required_columns.issubset(df.columns):
        raise ValueError("CSV must contain day, subject and minutes columns.")

    if df.empty:
        raise ValueError("No study records available.")

    df["day"] = pd.to_numeric(df["day"], errors="raise")
    df["minutes"] = pd.to_numeric(df["minutes"], errors="raise")

    if not df["day"].between(1, 7).all():
        raise ValueError("Day must be between 1 and 7.")

    if (df["day"] % 1 != 0).any():
        raise ValueError("Day must be a whole number.")

    if (df["minutes"] <= 0).any():
        raise ValueError("Minutes must be positive.")

    if (df["minutes"] % 1 != 0).any():
        raise ValueError("Minutes must be whole numbers.")

    if df["subject"].isna().any():
        raise ValueError("Subject cannot be empty.")

    df["day"] = df["day"].astype(int)
    df["minutes"] = df["minutes"].astype(int)

    return df


# Study Time Analysis using NumPy and Pandas
def show_summary():
    print("\n--- Study Summary ---")

    try:
        df = load_data()

        # Convert minutes column into NumPy array
        minutes_array = df["minutes"].to_numpy()

        # Calculate statistics using NumPy
        total_minutes = np.sum(minutes_array)
        average_minutes = np.mean(minutes_array)
        longest_minutes = np.max(minutes_array)

        longest_index = np.argmax(minutes_array)
        longest_session = df.iloc[longest_index]

        print("\n--- Overall Statistics ---")
        print(f"Total study time: {total_minutes} minutes")
        print(f"Average minutes per session: {average_minutes:.2f}")
        print(f"Longest study session: {longest_minutes} minutes")
        print(
            f"Longest session subject: {longest_session['subject']}"
        )
        print(
            f"Longest session day: {DAYS[longest_session['day']]}"
        )

        # Group study time by subject
        subject_summary = (
            df.groupby("subject")["minutes"].sum()
        )

        print("\n--- Total Study Time by Subject ---")
        print(subject_summary)

        # Group study time by day
        day_summary = (
            df.groupby("day")["minutes"].sum().sort_index()
        )

        print("\n--- Total Study Time by Day ---")
        for day, minutes in day_summary.items():
            print(f"{DAYS[day]}: {minutes} minutes")

    except FileNotFoundError:
        print("Error: study_log.csv file not found.")

    except pd.errors.EmptyDataError:
        print("Error: study_log.csv is empty.")

    except (ValueError, KeyError) as error:
        print(f"Data error: {error}")

    except OSError as error:
        print(f"File error: {error}")


# Generate and save charts using Matplotlib
def display_charts():
    print("\n--- Display Charts ---")

    try:
        df = load_data()

        os.makedirs(CHART_DIR, exist_ok=True)

        # Bar chart: Total minutes by subject
        subject_summary = (
            df.groupby("subject")["minutes"].sum()
        )

        plt.figure(figsize=(9, 5))
        subject_summary.plot(kind="bar")

        plt.title("Total Study Time by Subject")
        plt.xlabel("Subject")
        plt.ylabel("Total Minutes")
        plt.xticks(rotation=0)
        plt.tight_layout()

        subject_path = os.path.join(
            CHART_DIR, "subject_chart.png"
        )

        plt.savefig(subject_path)
        plt.close()

        print(f"Subject bar chart saved: {subject_path}")

        # Line chart: Total minutes by recorded day
        day_summary = (
            df.groupby("day")["minutes"].sum().sort_index()
        )

        day_labels = [
            DAYS[day] for day in day_summary.index
        ]

        plt.figure(figsize=(9, 5))
        plt.plot(
            day_labels,
            day_summary.values,
            marker="o"
        )

        plt.title("Total Study Time by Day")
        plt.xlabel("Day of the Week")
        plt.ylabel("Total Minutes")
        plt.grid(True)
        plt.tight_layout()

        daily_path = os.path.join(
            CHART_DIR, "daily_chart.png"
        )

        plt.savefig(daily_path)
        plt.close()

        print(f"Daily line chart saved: {daily_path}")

        print("\nBoth charts generated successfully!")

    except FileNotFoundError:
        print("Error: study_log.csv file not found.")

    except pd.errors.EmptyDataError:
        print("Error: study_log.csv is empty.")

    except (ValueError, KeyError) as error:
        print(f"Data error: {error}")

    except OSError as error:
        print(f"File error: {error}")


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
            print("Invalid choice! Enter a number between 1 and 5.")


if __name__ == "__main__":
    main()

