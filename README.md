# SnapClass

SnapClass is a classroom attendance app for teachers and students. Teachers can
create subjects, share enrolment codes or QR codes, take attendance from class
photos or enrolled voice profiles, review the results, and save attendance
sessions. Students can enrol in subjects and check their attendance summaries.

## Run the app

Requires Python 3.11 on Windows. From the project folder:

```powershell
.\run_app.bat
```

On the first run, the launcher creates the app's virtual environment and
installs the dependencies. Later runs reuse that environment and start
Streamlit directly.
Open [http://localhost:8501](http://localhost:8501).

## Features

- Teacher and student portals with registration and login
- Subject creation, roster management, and QR/code-based enrolment
- Photo-based attendance using registered face profiles
- Optional voice-profile enrolment and voice attendance
- Teacher review before attendance is saved
- Attendance summaries for teachers and students
- Local JSON storage when Supabase credentials are not configured

## Project folders

- `ai-attendance-project-app/` — Streamlit attendance application
- `ai-attendance-project-landing/` — Flask landing page and demo screenshots

The app's local attendance data and Supabase secrets are excluded from Git.
Never commit real credentials or personal attendance data.
