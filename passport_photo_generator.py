# -*- coding: utf-8 -*-
"""
Passport Photo Generator Module
Standalone module for generating passport-sized photos with customizable dimensions and layouts.
"""

from PIL import Image, ImageDraw, ImageFont
from typing import List, Tuple, Optional
import math


class PassportPhotoGenerator:
    """
    Generate passport-sized photos with customizable dimensions and layouts.
    """
    
    # Standard photo sizes (width, height in inches)
    STANDARD_SIZES = {
        'Passport (US)': (2.0, 2.0),
        'Passport (India)': (1.38, 1.77),
        'Passport (EU)': (1.38, 1.77),
        'Visa (US)': (2.0, 2.0),
        'ID Card': (1.0, 1.5),
        'Custom': None  # User-defined
    }
    
    # Standard paper sizes (width, height in inches)
    PAPER_SIZES = {
        '4x6 inch': (4, 6),
        '5x7 inch': (5, 7),
        '6x8 inch': (6, 8),
        'A4': (8.27, 11.69),
        'A5': (5.83, 8.27),
        'Letter': (8.5, 11),
        'Custom': None  # User-defined
    }
    
    def __init__(self, dpi: int = 300):
        """
        Initialize the generator.
        
        Args:
            dpi: Dots per inch for output quality (default: 300)
        """
        self.dpi = dpi
    
    def inches_to_pixels(self, inches: float) -> int:
        """Convert inches to pixels based on DPI."""
        return int(inches * self.dpi)
    
    def resize_to_passport(
        self,
        image: Image.Image,
        photo_width_inch: float,
        photo_height_inch: float
    ) -> Image.Image:
        """
        Resize and crop image to specified passport photo size.
        Maintains aspect ratio and centers the crop.
        
        Args:
            image: PIL Image object
            photo_width_inch: Target width in inches
            photo_height_inch: Target height in inches
        
        Returns:
            PIL Image object in passport size
        """
        target_width_px = self.inches_to_pixels(photo_width_inch)
        target_height_px = self.inches_to_pixels(photo_height_inch)
        
        # Calculate aspect ratios
        target_ratio = target_width_px / target_height_px
        img_ratio = image.width / image.height
        
        # Resize to fit passport dimensions
        if img_ratio > target_ratio:
            # Image is wider - fit to height
            new_height = target_height_px
            new_width = int(new_height * img_ratio)
        else:
            # Image is taller - fit to width
            new_width = target_width_px
            new_height = int(new_width / img_ratio)
        
        image = image.resize((new_width, new_height), Image.Resampling.LANCZOS)
        
        # Crop to exact passport size (center crop)
        left = (new_width - target_width_px) // 2
        top = (new_height - target_height_px) // 2
        right = left + target_width_px
        bottom = top + target_height_px
        
        return image.crop((left, top, right, bottom))
    
    def calculate_layout(
        self,
        paper_width_inch: float,
        paper_height_inch: float,
        photo_width_inch: float,
        photo_height_inch: float,
        margin_inch: float = 0.25
    ) -> Tuple[int, int]:
        """
        Calculate optimal layout (columns, rows) for photos on paper.
        
        Args:
            paper_width_inch: Paper width in inches
            paper_height_inch: Paper height in inches
            photo_width_inch: Photo width in inches
            photo_height_inch: Photo height in inches
            margin_inch: Minimum margin around edges in inches
        
        Returns:
            Tuple of (columns, rows)
        """
        usable_width = paper_width_inch - (2 * margin_inch)
        usable_height = paper_height_inch - (2 * margin_inch)
        
        cols = int(usable_width / photo_width_inch)
        rows = int(usable_height / photo_height_inch)
        
        # Ensure at least 1x1
        cols = max(1, cols)
        rows = max(1, rows)
        
        return (cols, rows)
    
    def create_print_sheet(
        self,
        passport_photos: List[Image.Image],
        paper_width_inch: float,
        paper_height_inch: float,
        photo_width_inch: float,
        photo_height_inch: float,
        add_cutting_guides: bool = True,
        margin_inch: float = 0.25
    ) -> Image.Image:
        """
        Arrange passport photos on a print sheet.
        
        Args:
            passport_photos: List of PIL Image objects (passport size)
            paper_width_inch: Paper width in inches
            paper_height_inch: Paper height in inches
            photo_width_inch: Photo width in inches
            photo_height_inch: Photo height in inches
            add_cutting_guides: Whether to add cutting guide lines
            margin_inch: Margin around edges in inches
        
        Returns:
            PIL Image object of the complete print sheet
        """
        # Convert to pixels
        sheet_width_px = self.inches_to_pixels(paper_width_inch)
        sheet_height_px = self.inches_to_pixels(paper_height_inch)
        photo_width_px = self.inches_to_pixels(photo_width_inch)
        photo_height_px = self.inches_to_pixels(photo_height_inch)
        
        # Calculate layout
        cols, rows = self.calculate_layout(
            paper_width_inch, paper_height_inch,
            photo_width_inch, photo_height_inch,
            margin_inch
        )
        
        # Create white background
        sheet = Image.new('RGB', (sheet_width_px, sheet_height_px), 'white')
        
        # Calculate spacing for even distribution
        total_photos = min(len(passport_photos), cols * rows)
        
        # Calculate margins and spacing
        h_spacing = (sheet_width_px - (cols * photo_width_px)) // (cols + 1)
        v_spacing = (sheet_height_px - (rows * photo_height_px)) // (rows + 1)
        
        # Place photos on sheet
        photo_idx = 0
        for row in range(rows):
            for col in range(cols):
                if photo_idx >= len(passport_photos):
                    break
                
                x = h_spacing + col * (photo_width_px + h_spacing)
                y = v_spacing + row * (photo_height_px + v_spacing)
                
                # Resize photo if needed
                photo = passport_photos[photo_idx]
                if photo.size != (photo_width_px, photo_height_px):
                    photo = photo.resize((photo_width_px, photo_height_px), Image.Resampling.LANCZOS)
                
                sheet.paste(photo, (x, y))
                photo_idx += 1
            
            if photo_idx >= len(passport_photos):
                break
        
        # Add cutting guides
        if add_cutting_guides:
            draw = ImageDraw.Draw(sheet)
            
            # Draw vertical grid lines
            for col in range(1, cols):
                x = h_spacing // 2 + col * (photo_width_px + h_spacing)
                draw.line([(x, 0), (x, sheet_height_px)], fill='lightgray', width=2)
            
            # Draw horizontal grid lines
            for row in range(1, rows):
                y = v_spacing // 2 + row * (photo_height_px + v_spacing)
                draw.line([(0, y), (sheet_width_px, y)], fill='lightgray', width=2)
        
        return sheet
    
    def process_batch(
        self,
        image_paths: List[str],
        photo_width_inch: float,
        photo_height_inch: float,
        paper_width_inch: float,
        paper_height_inch: float,
        photos_per_person: int = 4,
        add_cutting_guides: bool = True,
        progress_callback: Optional[callable] = None
    ) -> List[Image.Image]:
        """
        Process multiple images and create print sheets.
        
        Args:
            image_paths: List of paths to input images
            photo_width_inch: Photo width in inches
            photo_height_inch: Photo height in inches
            paper_width_inch: Paper width in inches
            paper_height_inch: Paper height in inches
            photos_per_person: Number of photos per person
            add_cutting_guides: Whether to add cutting guides
            progress_callback: Optional callback function(current, total, message)
        
        Returns:
            List of PIL Image objects (print sheets)
        """
        # Process all images to passport size
        all_passport_photos = []
        total_images = len(image_paths)
        
        for idx, image_path in enumerate(image_paths, 1):
            try:
                if progress_callback:
                    progress_callback(idx, total_images, f"Processing {image_path}")
                
                # Load image
                original = Image.open(image_path)
                
                # Convert to RGB if needed
                if original.mode != 'RGB':
                    original = original.convert('RGB')
                
                # Resize to passport size
                passport_photo = self.resize_to_passport(
                    original, photo_width_inch, photo_height_inch
                )
                
                # Create multiple copies
                for _ in range(photos_per_person):
                    all_passport_photos.append(passport_photo.copy())
                
            except Exception as e:
                print(f"Error processing {image_path}: {e}")
                continue
        
        if not all_passport_photos:
            return []
        
        # Calculate how many sheets needed
        cols, rows = self.calculate_layout(
            paper_width_inch, paper_height_inch,
            photo_width_inch, photo_height_inch
        )
        photos_per_sheet = cols * rows
        sheets_needed = math.ceil(len(all_passport_photos) / photos_per_sheet)
        
        # Create print sheets
        print_sheets = []
        for sheet_num in range(sheets_needed):
            if progress_callback:
                progress_callback(
                    sheet_num + 1, sheets_needed,
                    f"Creating print sheet {sheet_num + 1}/{sheets_needed}"
                )
            
            start_idx = sheet_num * photos_per_sheet
            end_idx = min(start_idx + photos_per_sheet, len(all_passport_photos))
            sheet_photos = all_passport_photos[start_idx:end_idx]
            
            sheet = self.create_print_sheet(
                sheet_photos,
                paper_width_inch, paper_height_inch,
                photo_width_inch, photo_height_inch,
                add_cutting_guides
            )
            
            print_sheets.append(sheet)
        
        return print_sheets


if __name__ == '__main__':
    # Test the module
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python passport_photo_generator.py <image_path>")
        sys.exit(1)
    
    generator = PassportPhotoGenerator(dpi=300)
    
    # Create a test sheet with standard US passport size on 4x6 paper
    sheets = generator.process_batch(
        [sys.argv[1]],
        photo_width_inch=2.0,
        photo_height_inch=2.0,
        paper_width_inch=4.0,
        paper_height_inch=6.0,
        photos_per_person=4
    )
    
    if sheets:
        sheets[0].save("passport_sheet.jpg", 'JPEG', quality=95, dpi=(300, 300))
        print("Passport photo sheet created: passport_sheet.jpg")
