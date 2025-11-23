@echo off
echo ========================================
echo  Passport Photo Studio
echo  Starting application...
echo ========================================
echo.

REM Check if Python 3.12 is installed
py -3.12 --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python 3.12 is not installed!
    echo Please install Python 3.12 from https://www.python.org/
    pause
    exit /b 1
)

REM Run the application
py -3.12 passport_photo_app.py

REM Keep window open if there's an error
if errorlevel 1 (
    echo.
    echo ERROR: Application failed to start!
    echo Please check the error message above.
    pause
)
