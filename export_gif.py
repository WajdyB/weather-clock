"""
GIF Export Functionality
Exports animation frames as GIF files
"""

import pygame
import os
from datetime import datetime

try:
    from PIL import Image
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False
    print("PIL/Pillow not available. GIF export disabled.")

class GIFExporter:
    def __init__(self):
        """Initialize GIF exporter"""
        self.available = PIL_AVAILABLE
        
        # Create exports directory
        self.export_dir = "exports"
        if not os.path.exists(self.export_dir):
            os.makedirs(self.export_dir)
    
    def pygame_surface_to_pil(self, surface):
        """Convert pygame surface to PIL Image"""
        if not self.available:
            return None
            
        # Convert pygame surface to PIL Image
        w, h = surface.get_size()
        raw = pygame.image.tostring(surface, 'RGB')
        pil_image = Image.frombytes('RGB', (w, h), raw)
        return pil_image
    
    def export_frames(self, frames, filename=None, duration=100):
        """Export list of pygame surfaces as GIF"""
        if not self.available or not frames:
            print("Cannot export GIF: PIL not available or no frames")
            return False
        
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"pixel_weather_clock_{timestamp}.gif"
        
        filepath = os.path.join(self.export_dir, filename)
        
        try:
            # Convert pygame surfaces to PIL Images
            pil_images = []
            for frame in frames:
                pil_image = self.pygame_surface_to_pil(frame)
                if pil_image:
                    pil_images.append(pil_image)
            
            if not pil_images:
                print("No valid frames to export")
                return False
            
            # Save as GIF
            pil_images[0].save(
                filepath,
                save_all=True,
                append_images=pil_images[1:],
                duration=duration,
                loop=0,
                optimize=True
            )
            
            print(f"GIF exported successfully: {filepath}")
            return True
            
        except Exception as e:
            print(f"Error exporting GIF: {e}")
            return False
    
    def is_available(self):
        """Check if GIF export is available"""
        return self.available
