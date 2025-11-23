# Passport Photo Studio - Setup Guide

## Windows Installation Guide

### Prerequisites

1. **Python 3.8 or higher** must be installed on your system.
   - Download from: https://www.python.org/downloads/
   - **IMPORTANT**: During installation, check "Add Python to PATH"

### Installation Steps

#### Step 1: Verify Python Installation

Open Command Prompt (cmd) and type:
```bash
python --version
```

You should see something like `Python 3.11.x`. If you get an error, Python is not installed or not in PATH.

#### Step 2: Install Dependencies

Navigate to the application folder in Command Prompt:
```bash
cd "C:\Users\Asad Bukhari\Desktop\Code_Base\passport size photo"
```

Install required packages:
```bash
pip install -r requirements.txt
```

This will install:
- **Pillow**: Image processing library
- **rembg**: AI-powered background removal
- **onnxruntime**: Machine learning runtime
- **numpy**: Numerical computing library

**Note**: The first time you run background removal, the AI model (~176MB) will be downloaded automatically. This only happens once.

#### Step 3: Run the Application

**Option A - Double-click method (Easiest):**
1. Double-click `run_app.bat` in the application folder
2. The application window will open

**Option B - Command line method:**
```bash
python passport_photo_app.py
```

### First-Time Setup

When you first run the application:

1. **AI Model Download**: The background removal feature will download the AI model (~176MB) on first use. This happens automatically and only once.

2. **Set Output Folder**: 
   - Go to File → Set Output Folder
   - Choose where you want processed images saved
   - Default is your Desktop

### Troubleshooting

#### "Python is not recognized..."
- Python is not installed or not in PATH
- Reinstall Python and check "Add Python to PATH"

#### "No module named 'rembg'"
- Dependencies not installed
- Run: `pip install -r requirements.txt`

#### Application won't start
- Check if all files are in the same folder:
  - `passport_photo_app.py`
  - `background_remover.py`
  - `passport_photo_generator.py`
  - `requirements.txt`

#### Background removal is slow
- First run downloads the AI model (one-time)
- Processing time depends on image size and quantity
- Large batches may take several minutes

#### Out of memory error
- Process fewer images at once
- Close other applications
- Reduce image resolution before processing

### Offline Usage

After the initial setup and AI model download, the application works completely offline:
- No internet connection required
- All processing happens locally on your computer
- Your images never leave your computer

### System Requirements

**Minimum:**
- Windows 7 or higher
- Python 3.8+
- 4 GB RAM
- 500 MB free disk space

**Recommended:**
- Windows 10 or higher
- Python 3.10+
- 8 GB RAM
- 1 GB free disk space
- SSD for faster processing

### Uninstallation

To remove the application:
1. Delete the application folder
2. (Optional) Uninstall Python packages:
   ```bash
   pip uninstall rembg onnxruntime
   ```

### Getting Help

If you encounter issues:
1. Check this guide's Troubleshooting section
2. Click Help → User Guide in the application
3. Ensure all files are present and Python is correctly installed

### Updates

To update the application:
1. Replace the Python files with new versions
2. Run: `pip install -r requirements.txt --upgrade`
