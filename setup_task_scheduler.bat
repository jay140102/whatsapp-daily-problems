@echo off
REM This script creates a Windows Task Scheduler task to run the daily problem sender every morning at 8 AM

set SCRIPT_PATH=%~dp0daily_problem_sender.py
set PYTHON_PATH=python

echo Creating Windows Task Scheduler task...
echo.

schtasks /Create /SC DAILY /TN "WhatsApp Daily Problem Sender" /TR "%PYTHON_PATH% \"%SCRIPT_PATH%\"" /ST 08:00 /F

if %ERRORLEVEL% EQU 0 (
    echo.
    echo ✅ Task created successfully!
    echo The script will run every day at 8:00 AM
    echo.
    echo To view the task: schtasks /Query /TN "WhatsApp Daily Problem Sender"
    echo To delete the task: schtasks /Delete /TN "WhatsApp Daily Problem Sender" /F
) else (
    echo.
    echo ❌ Failed to create task. Please run this script as Administrator.
)

echo.
pause
