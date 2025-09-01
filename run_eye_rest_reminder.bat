@echo off
REM 20-20-20 Eye Rest Reminder Launcher
REM This batch file starts the Python application

echo Starting 20-20-20 Eye Rest Reminder...

REM Change to the script directory
cd /d "%~dp0"

REM Run the Python script
python eye_rest_reminder.py

REM If Python is not in PATH, try py command
if errorlevel 1 (
    echo Python not found in PATH, trying 'py' command...
    py eye_rest_reminder.py
)

REM If still not working, try python3
if errorlevel 1 (
    echo Trying python3 command...
    python3 eye_rest_reminder.py
)

REM If all else fails, show error message
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python from https://python.org
    echo Make sure to check "Add Python to PATH" during installation
    pause
)
