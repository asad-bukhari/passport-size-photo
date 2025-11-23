# -*- coding: utf-8 -*-
"""
Background Remover Module
Standalone module for removing backgrounds from images with custom color options.
"""

import io
from rembg import remove
from PIL import Image
from typing import List, Tuple, Optional, Union


def hex_to_rgb(hex_color: str) -> Tuple[int, int, int]:
    """
    Convert hex color to RGB tuple.
    
    Args:
        hex_color: Hex color string (e.g., '#FF5733' or 'FF5733')
    
    Returns:
        Tuple of (R, G, B) values
    """
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))


def add_background_color(image: Image.Image, color: Union[str, Tuple[int, int, int]]) -> Image.Image:
    """
    Add a solid background color to a transparent image.
    
    Args:
        image: PIL Image object with transparency
        color: Tuple of (R, G, B) values or hex string
    
    Returns:
        PIL Image object with colored background
    """
    # Convert hex to RGB if needed
    if isinstance(color, str):
        color = hex_to_rgb(color)
    
    # Create a new image with the specified background color
    background = Image.new('RGB', image.size, color)
    
    # Paste the transparent image onto the colored background
    if image.mode == 'RGBA':
        background.paste(image, mask=image.split()[3])
    else:
        background.paste(image)
    
    return background


def remove_background(
    image_path: str,
    bg_color: Optional[Union[str, Tuple[int, int, int]]] = None,
    output_path: Optional[str] = None
) -> Image.Image:
    """
    Remove background from a single image.
    
    Args:
        image_path: Path to input image
        bg_color: Background color (RGB tuple, hex string, or None for transparent)
        output_path: Optional path to save the output image
    
    Returns:
        PIL Image object with background removed
    """
    # Load image
    with open(image_path, 'rb') as f:
        input_data = f.read()
    
    # Remove background
    output_data = remove(input_data)
    output_image = Image.open(io.BytesIO(output_data))
    
    # Add background color if specified
    if bg_color and bg_color != 'transparent':
        output_image = add_background_color(output_image, bg_color)
    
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
    progress_callback: Optional[callable] = None
) -> List[Tuple[str, Image.Image]]:
    """
    Remove background from multiple images.
    
    Args:
        image_paths: List of paths to input images
        bg_color: Background color (RGB tuple, hex string, or None for transparent)
        output_dir: Optional directory to save output images
        progress_callback: Optional callback function(current, total, filename)
    
    Returns:
        List of tuples (filename, processed_image)
    """
    results = []
    total = len(image_paths)
    
    for idx, image_path in enumerate(image_paths, 1):
        try:
            # Get filename
            import os
            filename = os.path.basename(image_path)
            
            # Progress callback
            if progress_callback:
                progress_callback(idx, total, filename)
            
            # Process image
            output_image = remove_background(image_path, bg_color)
            
            # Save if output directory provided
            if output_dir:
                import os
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
    # Test the module
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python background_remover.py <image_path> [bg_color]")
        print("Example: python background_remover.py photo.jpg white")
        sys.exit(1)
    
    image_path = sys.argv[1]
    bg_color = sys.argv[2] if len(sys.argv) > 2 else None
    
    if bg_color and bg_color in BACKGROUND_COLORS:
        bg_color = BACKGROUND_COLORS[bg_color]
    
    output_image = remove_background(image_path, bg_color, "output.png")
    print(f"Background removed! Saved to output.png")
