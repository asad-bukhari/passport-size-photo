@echo off
echo ========================================
echo  Passport Photo Studio - Build Installer
echo ========================================
echo.

REM Check for Python 3.12
py -3.12 --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python 3.12 is not installed!
    pause
    exit /b 1
)

echo Installing PyInstaller...
py -3.12 -m pip install pyinstaller
if errorlevel 1 (
    echo ERROR: Failed to install PyInstaller!
    pause
    exit /b 1
)

echo.
echo Building executable...
echo This may take a few minutes...
echo.

REM Build the installer
REM --noconfirm: Don't ask for confirmation to overwrite
REM --onefile: Bundle everything into one exe
REM --windowed: No console window
REM --name: Name of the executable
REM --clean: Clean cache
REM --add-data: Add necessary data files if any (none for now)
REM --hidden-import: Ensure imports are found

py -3.12 -m PyInstaller --noconfirm --onefile --windowed --clean ^
    --name "Passport Photo Studio" ^
    --hidden-import=PIL ^
    --hidden-import=PIL._tkinter_finder ^
    --hidden-import=cv2 ^
    --hidden-import=numpy ^
    passport_photo_app.py

if errorlevel 1 (
    echo.
    echo ERROR: Build failed!
    pause
    exit /b 1
)

echo.
echo ========================================
echo  BUILD SUCCESSFUL!
echo ========================================
echo.
echo The installer is located in the "dist" folder:
echo dist\Passport Photo Studio.exe
echo.
pause
