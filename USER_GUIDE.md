# Passport Photo Studio - User Guide

## 📸 Welcome to Passport Photo Studio

A professional desktop application for background removal and passport photo generation. Works completely offline after initial setup.

---

## Features Overview

### 🎨 Background Remover
- AI-powered background removal
- Multiple background color options (transparent, white, black, custom)
- Batch processing support
- High-quality output

### 📸 Passport Photo Generator
- Customizable photo sizes (passport, visa, ID, custom)
- Customizable paper sizes (4x6, A4, Letter, custom)
- Automatic layout optimization
- Configurable photos per person
- Cutting guides for easy separation
- 300 DPI print-ready output

---

## Getting Started

### Launching the Application

**Method 1 - Double-click:**
- Double-click `run_app.bat`

**Method 2 - Command line:**
```bash
python passport_photo_app.py
```

### Setting Output Folder

1. Click **File → Set Output Folder**
2. Choose where to save processed images
3. Default location: Desktop

---

## Using Background Remover

### Step-by-Step Guide

1. **Select Images**
   - Click **📁 Browse Files**
   - Select one or more images (JPEG, PNG, BMP)
   - Selected count will be displayed

2. **Choose Background Color**
   - **Transparent**: PNG with no background (default)
   - **White**: White background (JPEG)
   - **Black**: Black background (JPEG)
   - **Red/Blue/Gray**: Colored backgrounds
   - **Custom**: Choose any color using color picker

3. **Process Images**
   - Click **🎨 Remove Background**
   - Watch progress bar
   - Preview appears on the right

4. **Find Your Images**
   - Images saved to output folder
   - Named: `[original_name]_no_bg.png` or `.jpg`

### Tips for Best Results

✅ **DO:**
- Use high-resolution images (at least 1000x1000 pixels)
- Ensure good contrast between subject and background
- Use well-lit photos

❌ **AVOID:**
- Very low-resolution images
- Blurry or out-of-focus photos
- Subjects blending into background

---

## Using Passport Photo Generator

### Step-by-Step Guide

1. **Select Customer Photos**
   - Click **📁 Browse Files**
   - Select one or more customer photos
   - One photo per customer

2. **Choose Photo Size**
   - Select from standard sizes:
     - **Passport (US)**: 2.0" x 2.0"
     - **Passport (India/EU)**: 1.38" x 1.77"
     - **Visa (US)**: 2.0" x 2.0"
     - **ID Card**: 1.0" x 1.5"
   - Or click **⚙️ Custom Size** to enter your own dimensions

3. **Choose Paper Size**
   - Select from standard sizes:
     - **4x6 inch**: Fits 4 photos
     - **5x7 inch**: Fits 6 photos
     - **A4**: Fits 20 photos
     - **Letter**: Fits 20 photos
   - Or click **⚙️ Custom Size** to enter your own dimensions

4. **Set Photos Per Person**
   - Default: 4 photos per person
   - Adjust using spinner (1-20)

5. **Cutting Guides**
   - Keep checked to add light gray cutting lines
   - Uncheck for no guides

6. **Generate Photos**
   - Click **📸 Generate Passport Photos**
   - Watch progress bar
   - Preview appears on the right

7. **Print Your Sheets**
   - Sheets saved as: `passport_sheet_1.jpg`, `passport_sheet_2.jpg`, etc.
   - **Print Settings**:
     - **DPI**: 300
     - **Size**: Actual Size (100%)
     - **Scaling**: None
     - **Color Management**: Off

### Custom Size Examples

**For Visa Photos (2" x 2"):**
1. Click **⚙️ Custom Size** next to Photo Size
2. Enter Width: `2.0`, Height: `2.0`
3. Click OK

**For Custom Paper (6" x 8"):**
1. Click **⚙️ Custom Size** next to Paper Size
2. Enter Width: `6.0`, Height: `8.0`
3. Click OK

### Layout Calculation

The application automatically calculates the optimal layout:
- **4x6 paper** with **2x2 photos** = 4 photos per sheet
- **A4 paper** with **1.5x2 photos** = 20 photos per sheet
- **Custom sizes** = automatically calculated

### Tips for Best Results

✅ **DO:**
- Use front-facing, well-lit photos
- Ensure faces are clearly visible
- Use high-resolution images
- Check passport photo requirements for your country

❌ **AVOID:**
- Side-angle photos
- Photos with multiple people
- Low-quality or blurry images
- Photos with busy backgrounds (remove background first!)

---

## Workflow Examples

### Example 1: Passport Photos with White Background

1. **Tab 1 - Background Remover**:
   - Select customer photos
   - Choose "White" background
   - Process images
   
2. **Tab 2 - Passport Generator**:
   - Select the processed images (with white background)
   - Choose "Passport (US)" size
   - Choose "4x6 inch" paper
   - Set 4 photos per person
   - Generate sheets
   - Print!

### Example 2: Batch Processing for Multiple Customers

1. **Collect Photos**: Get photos from 10 customers
2. **Remove Backgrounds**: Process all 10 in Background Remover
3. **Generate Sheets**: Process all 10 in Passport Generator
4. **Result**: Get 10 sheets (one per customer, 4 photos each)

### Example 3: Custom ID Cards

1. **Set Custom Photo Size**: 1.5" x 2.0"
2. **Set Custom Paper Size**: 8.5" x 11" (Letter)
3. **Set Photos Per Person**: 8
4. **Generate**: Creates sheet with 8 ID-sized photos

---

## Keyboard Shortcuts

- **Ctrl+O**: Open files (when in file selection)
- **Alt+F4**: Close application
- **Tab**: Switch between tabs

---

## Frequently Asked Questions

### Q: Does this work offline?
**A:** Yes! After the initial AI model download (~176MB), everything works offline.

### Q: What image formats are supported?
**A:** JPEG, PNG, BMP. Most common formats are supported.

### Q: Can I process multiple images at once?
**A:** Yes! Both features support batch processing.

### Q: What DPI is the output?
**A:** All outputs are 300 DPI, perfect for professional printing.

### Q: Can I change the photo dimensions?
**A:** Yes! Use the "Custom Size" buttons to enter any dimensions.

### Q: Why is background removal slow?
**A:** First run downloads the AI model. After that, processing time depends on image size and quantity.

### Q: Can I use this for commercial purposes?
**A:** Yes! This tool is designed for photography shops and businesses.

### Q: Where are my processed images saved?
**A:** Check File → Set Output Folder. Default is Desktop.

### Q: Can I print directly from the app?
**A:** No, but the output JPG files are print-ready. Open them and print at 300 DPI, Actual Size.

### Q: What if I need a different photo size?
**A:** Use the Custom Size feature to enter any dimensions in inches.

---

## Printing Guide

### Recommended Print Settings

1. **Open the generated JPG file**
2. **Print Settings**:
   - Paper Size: Match your selected size (4x6, A4, etc.)
   - Quality: Best/High
   - DPI: 300
   - Scaling: None / Actual Size (100%)
   - Color Management: Off
   - Borderless: Optional

3. **Paper Recommendations**:
   - Glossy photo paper for best results
   - Matte photo paper for passport photos
   - Regular paper for proofs/testing

### Cutting the Photos

1. Use the light gray cutting guides
2. Use a paper cutter or sharp scissors
3. Cut along the center of the guide lines
4. For precision, use a ruler and craft knife

---

## Troubleshooting

### Application won't start
- Ensure Python is installed
- Run `pip install -r requirements.txt`
- Check all files are present

### Background removal not working
- First run downloads AI model (one-time, ~176MB)
- Ensure internet connection for first use
- Check image format is supported

### Photos look stretched or cropped
- Original image aspect ratio differs from target
- Application centers and crops automatically
- Use images with similar aspect ratio to target size

### Print size is wrong
- Ensure printer is set to "Actual Size (100%)"
- Turn off "Fit to Page" or "Scale to Fit"
- Check DPI is set to 300

### Out of memory
- Process fewer images at once
- Close other applications
- Reduce image resolution before processing

---

## Support

For additional help:
1. Check the **SETUP_GUIDE.md** for installation issues
2. Click **Help → About** in the application
3. Review this user guide

---

## Version Information

**Version**: 1.0  
**Last Updated**: 2025  
**Compatible with**: Windows 7, 8, 10, 11

---

**Enjoy using Passport Photo Studio! 📸**
