# -*- coding: utf-8 -*-
"""
Lightweight Background Remover Module
Fast background removal using color-based techniques (no AI required).
"""

import cv2
import numpy as np
from PIL import Image
from typing import List, Tuple, Optional, Union
import os


def hex_to_rgb(hex_color: str) -> Tuple[int, int, int]:
    """Convert hex color to RGB tuple."""
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))


def remove_background_simple(
    image_path: str,
    bg_color: Optional[Union[str, Tuple[int, int, int]]] = None,
    method: str = 'grabcut',
    output_path: Optional[str] = None
) -> Image.Image:
    """
    Remove background using lightweight methods.
    
    Args:
        image_path: Path to input image
        bg_color: Background color (RGB tuple, hex string, or None for transparent)
        method: 'grabcut' (automatic) or 'color' (for uniform backgrounds)
        output_path: Optional path to save the output image
    
    Returns:
        PIL Image object with background removed
    """
    # Read image
    img = cv2.imread(image_path)
    if img is None:
        raise ValueError(f"Could not read image: {image_path}")
    
    # Create mask using GrabCut algorithm (fast and effective)
    mask = np.zeros(img.shape[:2], np.uint8)
    
    # Define rectangle around the subject (assuming subject is in center)
    height, width = img.shape[:2]
    margin = int(min(height, width) * 0.05)  # 5% margin
    rect = (margin, margin, width - 2*margin, height - 2*margin)
    
    # Temporary arrays for GrabCut
    bgd_model = np.zeros((1, 65), np.float64)
    fgd_model = np.zeros((1, 65), np.float64)
    
    # Apply GrabCut (5 iterations is usually enough)
    cv2.grabCut(img, mask, rect, bgd_model, fgd_model, 5, cv2.GC_INIT_WITH_RECT)
    
    # Create binary mask (0 or 1)
    mask2 = np.where((mask == 2) | (mask == 0), 0, 1).astype('uint8')
    
    # Apply mask to image
    img_rgba = cv2.cvtColor(img, cv2.COLOR_BGR2BGRA)
    img_rgba[:, :, 3] = mask2 * 255
    
    # Convert to PIL Image
    output_image = Image.fromarray(cv2.cvtColor(img_rgba, cv2.COLOR_BGRA2RGBA))
    
    # Add background color if specified
    if bg_color and bg_color != 'transparent':
        if isinstance(bg_color, str):
            bg_color = hex_to_rgb(bg_color)
        
        # Create background
        background = Image.new('RGB', output_image.size, bg_color)
        background.paste(output_image, mask=output_image.split()[3])
        output_image = background
    
    # Save if output path provided
    if output_path:
        if bg_color and bg_color != 'transparent':
            output_image.save(output_path, 'JPEG', quality=95)
        else:
            output_image.save(output_path, 'PNG')
    
    return output_image


def remove_background_color_based(
    image_path: str,
    target_color: Tuple[int, int, int],
    tolerance: int = 50,
    bg_color: Optional[Union[str, Tuple[int, int, int]]] = None,
    output_path: Optional[str] = None
) -> Image.Image:
    """
    Remove background based on a specific color (like green screen).
    
    Args:
        image_path: Path to input image
        target_color: RGB color to remove (e.g., (0, 255, 0) for green)
        tolerance: Color tolerance (0-255)
        bg_color: Replacement background color
        output_path: Optional path to save the output image
    
    Returns:
        PIL Image object with background removed
    """
    # Read image
    img = cv2.imread(image_path)
    if img is None:
        raise ValueError(f"Could not read image: {image_path}")
    
    # Convert BGR to RGB
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    
    # Create mask based on color
    lower = np.array([max(0, c - tolerance) for c in target_color])
    upper = np.array([min(255, c + tolerance) for c in target_color])
    
    mask = cv2.inRange(img_rgb, lower, upper)
    mask_inv = cv2.bitwise_not(mask)
    
    # Create RGBA image
    img_rgba = cv2.cvtColor(img, cv2.COLOR_BGR2BGRA)
    img_rgba[:, :, 3] = mask_inv
    
    # Convert to PIL Image
    output_image = Image.fromarray(cv2.cvtColor(img_rgba, cv2.COLOR_BGRA2RGBA))
    
    # Add background color if specified
    if bg_color and bg_color != 'transparent':
        if isinstance(bg_color, str):
            bg_color = hex_to_rgb(bg_color)
        
        background = Image.new('RGB', output_image.size, bg_color)
        background.paste(output_image, mask=output_image.split()[3])
        output_image = background
    
    # Save if output path provided
    if output_path:
        if bg_color and bg_color != 'transparent':
            output_image.save(output_path, 'JPEG', quality=95)
        else:
            output_image.save(output_path, 'PNG')
    
    return output_image


def remove_background_batch(
    image_paths: List[str],
    bg_color: Optional[Union[str, Tuple[int, int, int]]] = None,
    output_dir: Optional[str] = None,
    progress_callback: Optional[callable] = None,
    method: str = 'grabcut'
) -> List[Tuple[str, Image.Image]]:
    """
    Remove background from multiple images.
    
    Args:
        image_paths: List of paths to input images
        bg_color: Background color (RGB tuple, hex string, or None for transparent)
        output_dir: Optional directory to save output images
        progress_callback: Optional callback function(current, total, filename)
        method: 'grabcut' for automatic or 'color' for color-based
    
    Returns:
        List of tuples (filename, processed_image)
    """
    results = []
    total = len(image_paths)
    
    for idx, image_path in enumerate(image_paths, 1):
        try:
            filename = os.path.basename(image_path)
            
            # Progress callback
            if progress_callback:
                progress_callback(idx, total, filename)
            
            # Process image
            output_image = remove_background_simple(image_path, bg_color, method)
            
            # Save if output directory provided
            if output_dir:
                base_name = os.path.splitext(filename)[0]
                if bg_color and bg_color != 'transparent':
                    output_path = os.path.join(output_dir, f"{base_name}_no_bg.jpg")
                    output_image.save(output_path, 'JPEG', quality=95)
                else:
                    output_path = os.path.join(output_dir, f"{base_name}_no_bg.png")
                    output_image.save(output_path, 'PNG')
            
            results.append((filename, output_image))
            
        except Exception as e:
            print(f"Error processing {image_path}: {e}")
            continue
    
    return results


# Predefined color options
BACKGROUND_COLORS = {
    'transparent': None,
    'white': (255, 255, 255),
    'black': (0, 0, 0),
    'red': (220, 53, 69),
    'blue': (13, 110, 253),
    'gray': (128, 128, 128),
}


if __name__ == '__main__':
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python background_remover_light.py <image_path> [bg_color]")
        print("Example: python background_remover_light.py photo.jpg white")
        sys.exit(1)
    
    image_path = sys.argv[1]
    bg_color = sys.argv[2] if len(sys.argv) > 2 else None
    
    if bg_color and bg_color in BACKGROUND_COLORS:
        bg_color = BACKGROUND_COLORS[bg_color]
    
    output_image = remove_background_simple(image_path, bg_color, output_path="output.png")
    print(f"Background removed! Saved to output.png")
