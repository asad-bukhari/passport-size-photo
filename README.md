# 📸 Passport Photo Studio

Professional desktop application for background removal and passport photo generation. Works completely offline on Windows.

![Version](https://img.shields.io/badge/version-1.0-blue)
![Python](https://img.shields.io/badge/python-3.8+-green)
![Platform](https://img.shields.io/badge/platform-Windows-lightgrey)

## ✨ Features

### 🎨 Background Remover
- **AI-Powered**: Advanced background removal using deep learning
- **Multiple Backgrounds**: Transparent, white, black, or any custom color
- **Batch Processing**: Process multiple images at once
- **High Quality**: Preserves image quality and details

### 📸 Passport Photo Generator
- **Customizable Photo Sizes**: Standard passport sizes or custom dimensions
- **Customizable Paper Sizes**: 4x6, A4, Letter, or custom sizes
- **Smart Layout**: Automatic optimal arrangement calculation
- **Print Ready**: 300 DPI high-quality output
- **Cutting Guides**: Optional guide lines for easy cutting
- **Flexible**: Set any number of photos per person

## 🚀 Quick Start

### Installation

1. **Install Python 3.8+** from [python.org](https://python.org)
   - ⚠️ Check "Add Python to PATH" during installation

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Application**
   - Double-click `run_app.bat`, or
   - Run: `python passport_photo_app.py`

📖 **Detailed instructions**: See [SETUP_GUIDE.md](SETUP_GUIDE.md)

## 📖 Usage

### Background Removal

1. Select images using "Browse Files"
2. Choose background color (transparent, white, black, custom)
3. Click "Remove Background"
4. Find processed images in output folder

### Passport Photo Generation

1. Select customer photos using "Browse Files"
2. Choose photo size (or set custom)
3. Choose paper size (or set custom)
4. Set photos per person (default: 4)
5. Click "Generate Passport Photos"
6. Print sheets at 300 DPI, Actual Size

📖 **Complete guide**: See [USER_GUIDE.md](USER_GUIDE.md)

## 📋 Standard Sizes

### Photo Sizes
- Passport (US): 2.0" × 2.0"
- Passport (India/EU): 1.38" × 1.77"
- Visa (US): 2.0" × 2.0"
- ID Card: 1.0" × 1.5"
- **Custom**: Any size you need

### Paper Sizes
- 4×6 inch
- 5×7 inch
- A4 (8.27" × 11.69")
- Letter (8.5" × 11")
- **Custom**: Any size you need

## 🖥️ System Requirements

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

## 📦 Files Included

```
passport size photo/
├── passport_photo_app.py          # Main GUI application
├── background_remover.py          # Background removal module
├── passport_photo_generator.py    # Photo generation module
├── requirements.txt               # Python dependencies
├── run_app.bat                    # Windows launcher
├── SETUP_GUIDE.md                 # Installation guide
├── USER_GUIDE.md                  # User manual
└── README.md                      # This file
```

## 🔧 Dependencies

- **Pillow**: Image processing
- **rembg**: AI background removal
- **onnxruntime**: Machine learning runtime
- **numpy**: Numerical computing

## 🌐 Offline Usage

After initial setup, the application works **100% offline**:
- ✅ No internet required (after first-time AI model download)
- ✅ All processing happens locally
- ✅ Your images never leave your computer
- ✅ Complete privacy and security

## ❓ FAQ

**Q: Does this work offline?**  
A: Yes! After downloading the AI model (~176MB) on first use, everything works offline.

**Q: Can I customize photo sizes?**  
A: Yes! Click "Custom Size" to enter any dimensions in inches.

**Q: What image formats are supported?**  
A: JPEG, PNG, and BMP.

**Q: Can I process multiple images at once?**  
A: Yes! Both features support batch processing.

**Q: What DPI is the output?**  
A: All outputs are 300 DPI, perfect for professional printing.

## 🐛 Troubleshooting

**Application won't start:**
- Ensure Python is installed and in PATH
- Run: `pip install -r requirements.txt`

**Background removal not working:**
- First run downloads AI model (requires internet once)
- Check image format is supported

**Print size is wrong:**
- Set printer to "Actual Size (100%)"
- Ensure DPI is set to 300
- Turn off "Fit to Page"

📖 **More help**: See [SETUP_GUIDE.md](SETUP_GUIDE.md) and [USER_GUIDE.md](USER_GUIDE.md)

## 📄 License

This project is provided as-is for personal and commercial use.

## 🤝 Support

For issues or questions:
1. Check [SETUP_GUIDE.md](SETUP_GUIDE.md) for installation help
2. Check [USER_GUIDE.md](USER_GUIDE.md) for usage instructions
3. Review the troubleshooting sections

## 🎯 Use Cases

- Photography studios
- Passport photo services
- ID card production
- Visa application photos
- School ID photos
- Professional headshots
- E-commerce product photos (background removal)

---

**Made with ❤️ for professional photographers and photo studios**
