@echo off
setlocal
cd /d "%~dp0"

set "VENV=%~dp0.venv"
set "PYTHON=%VENV%\Scripts\python.exe"

if not exist "%PYTHON%" (
	py -3.11 -m venv "%VENV%"
	if errorlevel 1 (
		echo Python 3.11 is required. Install Python 3.11 and try again.
		pause
		exit /b 1
	)
)

if not exist "%VENV%\.requirements-installed" (
	"%PYTHON%" -m pip install -r "%~dp0requirements.txt"
	if errorlevel 1 (
		echo Dependency installation failed. Check the error above and try again.
		pause
		exit /b 1
	)
	"%PYTHON%" -m pip install --no-deps resemblyzer
	if errorlevel 1 (
		echo Voice dependency installation failed. Check the error above and try again.
		pause
		exit /b 1
	)
	type nul > "%VENV%\.requirements-installed"
)

"%PYTHON%" -m streamlit run app.py --server.headless true --server.port 8501
if errorlevel 1 pause
