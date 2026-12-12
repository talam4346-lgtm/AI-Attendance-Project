# AI Attendance Project

## Start the app

Double-click `run_app.bat`. On the first run it creates a Python 3.11 virtual
environment and installs the dependencies. Then open:

http://localhost:8501

Or run it from PowerShell:

```powershell
Set-Location .\ai-attendance-project-app
.\run_app.bat
```

To run the setup steps manually:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip install --no-deps resemblyzer
.\.venv\Scripts\python.exe -m streamlit run app.py
```

## First use

1. Choose **Teacher**.
2. Register or log in with the saved teacher account.
3. Create a subject.
4. Enroll students and register their face data.
5. Use **Take Attendance** to scan photos.

The app has a local database fallback, so it works without Supabase credentials. Local users, subjects, students, and attendance are saved in `src/database/local_data.json`. This file is intentionally ignored by Git because it contains local account and attendance data.

If Supabase is configured later, create `.streamlit/secrets.toml` with:

```toml
SUPABASE_URL = "your-supabase-url"
SUPABASE_KEY = "your-supabase-key"
```