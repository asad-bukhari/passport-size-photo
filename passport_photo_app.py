# -*- coding: utf-8 -*-
"""
Passport Photo Desktop Application
Main GUI application combining background removal and passport photo generation.
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, colorchooser
from PIL import Image, ImageTk
import os
import threading
from typing import List, Optional
import json

# Import our custom modules
from background_remover_light import remove_background_batch, BACKGROUND_COLORS
from passport_photo_generator import PassportPhotoGenerator


class PassportPhotoApp:
    """Main application window."""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Passport Photo Studio - Professional Photo Tool")
        self.root.geometry("1000x700")
        self.root.minsize(900, 600)
        
        # Configure style
        self.setup_styles()
        
        # Variables
        self.selected_files = []
        self.output_dir = os.path.join(os.path.expanduser("~"), "Desktop")
        self.settings_file = "app_settings.json"
        self.load_settings()
        
        # Create main UI
        self.create_menu()
        self.create_main_ui()
        
        # Center window
        self.center_window()
    
    def setup_styles(self):
        """Configure ttk styles for modern look."""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure colors
        bg_color = '#f0f0f0'
        accent_color = '#0078d4'
        
        style.configure('TFrame', background=bg_color)
        style.configure('TLabel', background=bg_color, font=('Segoe UI', 10))
        style.configure('Title.TLabel', font=('Segoe UI', 16, 'bold'), foreground=accent_color)
        style.configure('Subtitle.TLabel', font=('Segoe UI', 11, 'bold'))
        style.configure('TButton', font=('Segoe UI', 10), padding=8)
        style.configure('Accent.TButton', font=('Segoe UI', 10, 'bold'))
        
    def center_window(self):
        """Center the window on screen."""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
    
    def create_menu(self):
        """Create menu bar."""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Set Output Folder", command=self.select_output_folder)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)
        
        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="User Guide", command=self.show_help)
        help_menu.add_command(label="About", command=self.show_about)
    
    def create_main_ui(self):
        """Create main user interface."""
        # Header
        header_frame = ttk.Frame(self.root)
        header_frame.pack(fill='x', padx=20, pady=10)
        
        ttk.Label(
            header_frame,
            text="📸 Passport Photo Studio",
            style='Title.TLabel'
        ).pack(anchor='w')
        
        ttk.Label(
            header_frame,
            text="Professional background removal and passport photo generation tool",
            font=('Segoe UI', 9)
        ).pack(anchor='w', pady=(5, 0))
        
        # Notebook (tabs)
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Create tabs
        self.create_background_remover_tab()
        self.create_passport_generator_tab()
        
        # Status bar
        self.status_var = tk.StringVar(value="Ready")
        status_bar = ttk.Label(
            self.root,
            textvariable=self.status_var,
            relief='sunken',
            anchor='w'
        )
        # Developer Credit
        developer_label = ttk.Label(
            self.root,
            text="Developer by Asad Bukhari 0349-1590380",
            font=('Segoe UI', 9, 'italic'),
            foreground='#666666'
        )
        developer_label.pack(side='bottom', pady=(0, 5))

        status_bar.pack(fill='x', side='bottom')
    
    def create_background_remover_tab(self):
        """Create background removal tab."""
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="  Background Remover  ")
        
        # Main container
        container = ttk.Frame(tab)
        container.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Left panel - Controls
        left_panel = ttk.Frame(container)
        left_panel.pack(side='left', fill='both', expand=True)
        
        # File selection
        ttk.Label(left_panel, text="Select Images", style='Subtitle.TLabel').pack(anchor='w', pady=(0, 10))
        
        file_frame = ttk.Frame(left_panel)
        file_frame.pack(fill='x', pady=(0, 20))
        
        ttk.Button(
            file_frame,
            text="📁 Browse Files",
            command=lambda: self.select_files('bg_remover')
        ).pack(side='left', padx=(0, 10))
        
        self.bg_files_label = ttk.Label(file_frame, text="No files selected")
        self.bg_files_label.pack(side='left')
        
        # Background color selection
        ttk.Label(left_panel, text="Background Color", style='Subtitle.TLabel').pack(anchor='w', pady=(0, 10))
        
        self.bg_color_var = tk.StringVar(value='transparent')
        
        color_frame = ttk.Frame(left_panel)
        color_frame.pack(fill='x', pady=(0, 20))
        
        colors = [
            ('Transparent', 'transparent'),
            ('White', 'white'),
            ('Black', 'black'),
            ('Red', 'red'),
            ('Blue', 'blue'),
            ('Gray', 'gray'),
            ('Custom...', 'custom')
        ]
        
        for idx, (label, value) in enumerate(colors):
            ttk.Radiobutton(
                color_frame,
                text=label,
                variable=self.bg_color_var,
                value=value,
                command=self.on_bg_color_change
            ).grid(row=idx // 2, column=idx % 2, sticky='w', padx=5, pady=2)
        
        self.custom_color = None
        
        # Progress
        ttk.Label(left_panel, text="Progress", style='Subtitle.TLabel').pack(anchor='w', pady=(0, 10))
        
        self.bg_progress = ttk.Progressbar(left_panel, mode='determinate')
        self.bg_progress.pack(fill='x', pady=(0, 10))
        
        self.bg_progress_label = ttk.Label(left_panel, text="")
        self.bg_progress_label.pack(anchor='w')
        
        # Process button
        ttk.Button(
            left_panel,
            text="🎨 Remove Background",
            style='Accent.TButton',
            command=self.process_background_removal
        ).pack(pady=20, fill='x')
        
        # Right panel - Preview
        right_panel = ttk.Frame(container)
        right_panel.pack(side='right', fill='both', padx=(20, 0))
        
        ttk.Label(right_panel, text="Preview", style='Subtitle.TLabel').pack(anchor='w', pady=(0, 10))
        
        preview_frame = ttk.Frame(right_panel, relief='solid', borderwidth=1)
        preview_frame.pack(fill='both', expand=True)
        
        self.bg_preview_label = ttk.Label(preview_frame, text="No preview available", anchor='center')
        self.bg_preview_label.pack(fill='both', expand=True, padx=20, pady=20)
    
    def create_passport_generator_tab(self):
        """Create passport photo generator tab."""
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="  Passport Photo Generator  ")
        
        # Main container
        container = ttk.Frame(tab)
        container.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Left panel - Controls
        left_panel = ttk.Frame(container)
        left_panel.pack(side='left', fill='both', expand=True)
        
        # File selection
        ttk.Label(left_panel, text="Select Customer Photos", style='Subtitle.TLabel').pack(anchor='w', pady=(0, 10))
        
        file_frame = ttk.Frame(left_panel)
        file_frame.pack(fill='x', pady=(0, 20))
        
        ttk.Button(
            file_frame,
            text="📁 Browse Files",
            command=lambda: self.select_files('passport')
        ).pack(side='left', padx=(0, 10))
        
        self.passport_files_label = ttk.Label(file_frame, text="No files selected")
        self.passport_files_label.pack(side='left')
        
        # Photo size selection
        ttk.Label(left_panel, text="Photo Size", style='Subtitle.TLabel').pack(anchor='w', pady=(0, 10))
        
        size_frame = ttk.Frame(left_panel)
        size_frame.pack(fill='x', pady=(0, 10))
        
        self.photo_size_var = tk.StringVar(value='Passport (US)')
        photo_sizes = list(PassportPhotoGenerator.STANDARD_SIZES.keys())
        
        ttk.Combobox(
            size_frame,
            textvariable=self.photo_size_var,
            values=photo_sizes,
            state='readonly',
            width=25
        ).pack(side='left', padx=(0, 10))
        
        ttk.Button(
            size_frame,
            text="⚙️ Custom Size",
            command=self.set_custom_photo_size
        ).pack(side='left')
        
        self.custom_photo_size = None
        
        # Paper size selection
        ttk.Label(left_panel, text="Paper Size", style='Subtitle.TLabel').pack(anchor='w', pady=(10, 10))
        
        paper_frame = ttk.Frame(left_panel)
        paper_frame.pack(fill='x', pady=(0, 10))
        
        self.paper_size_var = tk.StringVar(value='4x6 inch')
        paper_sizes = list(PassportPhotoGenerator.PAPER_SIZES.keys())
        
        ttk.Combobox(
            paper_frame,
            textvariable=self.paper_size_var,
            values=paper_sizes,
            state='readonly',
            width=25
        ).pack(side='left', padx=(0, 10))
        
        ttk.Button(
            paper_frame,
            text="⚙️ Custom Size",
            command=self.set_custom_paper_size
        ).pack(side='left')
        
        self.custom_paper_size = None
        
        # Photos per person
        ttk.Label(left_panel, text="Photos per Person", style='Subtitle.TLabel').pack(anchor='w', pady=(10, 10))
        
        photos_frame = ttk.Frame(left_panel)
        photos_frame.pack(fill='x', pady=(0, 20))
        
        self.photos_per_person_var = tk.IntVar(value=4)
        ttk.Spinbox(
            photos_frame,
            from_=1,
            to=20,
            textvariable=self.photos_per_person_var,
            width=10
        ).pack(side='left')
        
        # Cutting guides
        self.cutting_guides_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(
            left_panel,
            text="Add cutting guides",
            variable=self.cutting_guides_var
        ).pack(anchor='w', pady=(0, 20))
        
        # Progress
        ttk.Label(left_panel, text="Progress", style='Subtitle.TLabel').pack(anchor='w', pady=(0, 10))
        
        self.passport_progress = ttk.Progressbar(left_panel, mode='determinate')
        self.passport_progress.pack(fill='x', pady=(0, 10))
        
        self.passport_progress_label = ttk.Label(left_panel, text="")
        self.passport_progress_label.pack(anchor='w')
        
        # Process button
        ttk.Button(
            left_panel,
            text="📸 Generate Passport Photos",
            style='Accent.TButton',
            command=self.process_passport_generation
        ).pack(pady=20, fill='x')
        
        # Right panel - Preview
        right_panel = ttk.Frame(container)
        right_panel.pack(side='right', fill='both', padx=(20, 0))
        
        ttk.Label(right_panel, text="Preview", style='Subtitle.TLabel').pack(anchor='w', pady=(0, 10))
        
        preview_frame = ttk.Frame(right_panel, relief='solid', borderwidth=1)
        preview_frame.pack(fill='both', expand=True)
        
        self.passport_preview_label = ttk.Label(preview_frame, text="No preview available", anchor='center')
        self.passport_preview_label.pack(fill='both', expand=True, padx=20, pady=20)
    
    def select_files(self, tab_type):
        """Select image files."""
        files = filedialog.askopenfilenames(
            title="Select Images",
            filetypes=[
                ("Image files", "*.jpg *.jpeg *.png *.bmp"),
                ("All files", "*.*")
            ]
        )
        
        if files:
            self.selected_files = list(files)
            count = len(files)
            
            if tab_type == 'bg_remover':
                self.bg_files_label.config(text=f"{count} file(s) selected")
            else:
                self.passport_files_label.config(text=f"{count} file(s) selected")
            
            self.status_var.set(f"Selected {count} file(s)")
    
    def select_output_folder(self):
        """Select output folder."""
        folder = filedialog.askdirectory(title="Select Output Folder")
        if folder:
            self.output_dir = folder
            self.status_var.set(f"Output folder: {folder}")
            self.save_settings()
    
    def on_bg_color_change(self):
        """Handle background color change."""
        if self.bg_color_var.get() == 'custom':
            color = colorchooser.askcolor(title="Choose Background Color")
            if color[0]:
                self.custom_color = tuple(int(c) for c in color[0])
            else:
                self.bg_color_var.set('transparent')
    
    def set_custom_photo_size(self):
        """Set custom photo size."""
        dialog = CustomSizeDialog(self.root, "Custom Photo Size")
        if dialog.result:
            self.custom_photo_size = dialog.result
            self.photo_size_var.set('Custom')
            messagebox.showinfo("Success", f"Custom photo size set: {dialog.result[0]}\" x {dialog.result[1]}\"")
    
    def set_custom_paper_size(self):
        """Set custom paper size."""
        dialog = CustomSizeDialog(self.root, "Custom Paper Size")
        if dialog.result:
            self.custom_paper_size = dialog.result
            self.paper_size_var.set('Custom')
            messagebox.showinfo("Success", f"Custom paper size set: {dialog.result[0]}\" x {dialog.result[1]}\"")
    
    def process_background_removal(self):
        """Process background removal in separate thread."""
        if not self.selected_files:
            messagebox.showwarning("No Files", "Please select images first!")
            return
        
        # Get background color
        bg_color = self.bg_color_var.get()
        if bg_color == 'custom':
            if not self.custom_color:
                messagebox.showwarning("No Color", "Please select a custom color!")
                return
            bg_color = self.custom_color
        elif bg_color in BACKGROUND_COLORS:
            bg_color = BACKGROUND_COLORS[bg_color]
        
        # Run in thread
        thread = threading.Thread(
            target=self._process_bg_removal_thread,
            args=(self.selected_files.copy(), bg_color)
        )
        thread.daemon = True
        thread.start()
    
    def _process_bg_removal_thread(self, files, bg_color):
        """Background removal processing thread."""
        try:
            self.status_var.set("Processing...")
            self.bg_progress['value'] = 0
            
            def progress_callback(current, total, filename):
                progress = (current / total) * 100
                self.bg_progress['value'] = progress
                self.bg_progress_label.config(text=f"Processing {current}/{total}: {os.path.basename(filename)}")
                self.root.update_idletasks()
            
            # Process images
            results = remove_background_batch(
                files,
                bg_color,
                self.output_dir,
                progress_callback
            )
            
            # Show preview of first result
            if results:
                self.show_preview(results[0][1], self.bg_preview_label)
            
            self.status_var.set(f"Completed! Processed {len(results)} image(s)")
            messagebox.showinfo(
                "Success",
                f"Background removed from {len(results)} image(s)!\n\nSaved to: {self.output_dir}"
            )
            
        except Exception as e:
            self.status_var.set("Error occurred")
            messagebox.showerror("Error", f"An error occurred:\n{str(e)}")
        finally:
            self.bg_progress['value'] = 0
            self.bg_progress_label.config(text="")
    
    def process_passport_generation(self):
        """Process passport photo generation in separate thread."""
        if not self.selected_files:
            messagebox.showwarning("No Files", "Please select images first!")
            return
        
        # Get photo size
        photo_size_name = self.photo_size_var.get()
        if photo_size_name == 'Custom':
            if not self.custom_photo_size:
                messagebox.showwarning("No Size", "Please set a custom photo size!")
                return
            photo_size = self.custom_photo_size
        else:
            photo_size = PassportPhotoGenerator.STANDARD_SIZES[photo_size_name]
        
        # Get paper size
        paper_size_name = self.paper_size_var.get()
        if paper_size_name == 'Custom':
            if not self.custom_paper_size:
                messagebox.showwarning("No Size", "Please set a custom paper size!")
                return
            paper_size = self.custom_paper_size
        else:
            paper_size = PassportPhotoGenerator.PAPER_SIZES[paper_size_name]
        
        # Run in thread
        thread = threading.Thread(
            target=self._process_passport_thread,
            args=(self.selected_files.copy(), photo_size, paper_size)
        )
        thread.daemon = True
        thread.start()
    
    def _process_passport_thread(self, files, photo_size, paper_size):
        """Passport generation processing thread."""
        try:
            self.status_var.set("Processing...")
            self.passport_progress['value'] = 0
            
            def progress_callback(current, total, message):
                progress = (current / total) * 100
                self.passport_progress['value'] = progress
                self.passport_progress_label.config(text=message)
                self.root.update_idletasks()
            
            # Create generator
            generator = PassportPhotoGenerator(dpi=300)
            
            # Process images
            sheets = generator.process_batch(
                files,
                photo_width_inch=photo_size[0],
                photo_height_inch=photo_size[1],
                paper_width_inch=paper_size[0],
                paper_height_inch=paper_size[1],
                photos_per_person=self.photos_per_person_var.get(),
                add_cutting_guides=self.cutting_guides_var.get(),
                progress_callback=progress_callback
            )
            
            # Save sheets
            if sheets:
                for idx, sheet in enumerate(sheets, 1):
                    output_path = os.path.join(
                        self.output_dir,
                        f"passport_sheet_{idx}.jpg"
                    )
                    sheet.save(output_path, 'JPEG', quality=95, dpi=(300, 300))
                
                # Show preview of first sheet
                self.show_preview(sheets[0], self.passport_preview_label)
                
                self.status_var.set(f"Completed! Generated {len(sheets)} sheet(s)")
                messagebox.showinfo(
                    "Success",
                    f"Generated {len(sheets)} passport photo sheet(s)!\n\nSaved to: {self.output_dir}\n\nPrint at 300 DPI, Actual Size (100%)"
                )
            else:
                messagebox.showwarning("No Output", "No sheets were generated. Please check your images.")
            
        except Exception as e:
            self.status_var.set("Error occurred")
            messagebox.showerror("Error", f"An error occurred:\n{str(e)}")
        finally:
            self.passport_progress['value'] = 0
            self.passport_progress_label.config(text="")
    
    def show_preview(self, image, label):
        """Show image preview in label."""
        try:
            # Resize for preview
            max_size = (300, 400)
            image.thumbnail(max_size, Image.Resampling.LANCZOS)
            
            # Convert to PhotoImage
            photo = ImageTk.PhotoImage(image)
            
            # Update label
            label.config(image=photo, text="")
            label.image = photo  # Keep reference
        except Exception as e:
            print(f"Error showing preview: {e}")
    
    def show_help(self):
        """Show help dialog."""
        help_text = """
Passport Photo Studio - User Guide

BACKGROUND REMOVER:
1. Click 'Browse Files' to select images
2. Choose background color (transparent, white, black, etc.)
3. Click 'Remove Background' to process
4. Images will be saved to output folder

PASSPORT PHOTO GENERATOR:
1. Click 'Browse Files' to select customer photos
2. Select photo size (or set custom size)
3. Select paper size (or set custom size)
4. Set photos per person (default: 4)
5. Click 'Generate Passport Photos'
6. Print sheets at 300 DPI, Actual Size

OUTPUT FOLDER:
Use File > Set Output Folder to change save location
Default: Desktop

For more help, visit our documentation.
        """
        messagebox.showinfo("User Guide", help_text)
    
    def show_about(self):
        """Show about dialog."""
        about_text = """
Passport Photo Studio
Version 1.0

Professional background removal and 
passport photo generation tool.

Features:
• AI-powered background removal
• Customizable photo sizes
• Customizable paper sizes
• Batch processing
• High-quality 300 DPI output

© 2025 Passport Photo Studio
        """
        messagebox.showinfo("About", about_text)
    
    def load_settings(self):
        """Load saved settings."""
        try:
            if os.path.exists(self.settings_file):
                with open(self.settings_file, 'r') as f:
                    settings = json.load(f)
                    self.output_dir = settings.get('output_dir', self.output_dir)
        except:
            pass
    
    def save_settings(self):
        """Save settings."""
        try:
            settings = {
                'output_dir': self.output_dir
            }
            with open(self.settings_file, 'w') as f:
                json.dump(settings, f)
        except:
            pass


class CustomSizeDialog:
    """Dialog for entering custom dimensions."""
    
    def __init__(self, parent, title):
        self.result = None
        
        self.dialog = tk.Toplevel(parent)
        self.dialog.title(title)
        self.dialog.geometry("300x150")
        self.dialog.transient(parent)
        self.dialog.grab_set()
        
        # Center dialog
        self.dialog.update_idletasks()
        x = parent.winfo_x() + (parent.winfo_width() // 2) - (300 // 2)
        y = parent.winfo_y() + (parent.winfo_height() // 2) - (150 // 2)
        self.dialog.geometry(f"300x150+{x}+{y}")
        
        # Width
        ttk.Label(self.dialog, text="Width (inches):").pack(pady=(20, 5))
        self.width_var = tk.DoubleVar(value=2.0)
        ttk.Entry(self.dialog, textvariable=self.width_var, width=15).pack()
        
        # Height
        ttk.Label(self.dialog, text="Height (inches):").pack(pady=(10, 5))
        self.height_var = tk.DoubleVar(value=2.0)
        ttk.Entry(self.dialog, textvariable=self.height_var, width=15).pack()
        
        # Buttons
        btn_frame = ttk.Frame(self.dialog)
        btn_frame.pack(pady=20)
        
        ttk.Button(btn_frame, text="OK", command=self.ok).pack(side='left', padx=5)
        ttk.Button(btn_frame, text="Cancel", command=self.cancel).pack(side='left', padx=5)
        
        self.dialog.wait_window()
    
    def ok(self):
        try:
            width = self.width_var.get()
            height = self.height_var.get()
            
            if width <= 0 or height <= 0:
                messagebox.showerror("Invalid Input", "Dimensions must be positive numbers!")
                return
            
            self.result = (width, height)
            self.dialog.destroy()
        except:
            messagebox.showerror("Invalid Input", "Please enter valid numbers!")
    
    def cancel(self):
        self.dialog.destroy()


def main():
    """Main entry point."""
    root = tk.Tk()
    app = PassportPhotoApp(root)
    root.mainloop()


if __name__ == '__main__':
    main()
