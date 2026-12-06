# Weekly Study Time Tracker

## Project Overview
A menu-driven Python application that allows students to record, view, analyse, and visualize their weekly study time.

## Program Design

### 1. Record Fields
Each study session contains three fields:
- **Day:** Integer from 1 to 7 (Monday to Sunday).
- **Subject:** Name of the subject.
- **Minutes:** Positive whole number representing study duration.

### 2. Menu Options
1. Add Study Session
2. View All Sessions
3. Show Study Summary
4. Display Charts
5. Exit

### 3. Functions
- `add_session()` – Adds a new study session.
- `view_sessions()` – Displays saved sessions.
- `show_summary()` – Calculates study statistics.
- `display_charts()` – Generates visualizations.
- `main()` – Controls the application menu.

### 4. Technologies
- Python
- CSV
- NumPy
- Pandas
- Matplotlib

### 5. Data Storage
All study sessions will be stored in `study_log.csv` so records remain available between program executions.
