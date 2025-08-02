#!/usr/bin/env python3
"""
Asset Setup Script
Creates necessary directories and placeholder assets
"""

import os
import pygame

def create_directories():
    """Create necessary asset directories"""
    directories = [
        "assets",
        "assets/backgrounds",
        "assets/sprites", 
        "assets/fonts",
        "exports"
    ]
    
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"Created directory: {directory}")

def create_placeholder_assets():
    """Create simple placeholder assets"""
    pygame.init()
    
    # Create simple background images
    backgrounds = {
        "sunny.png": (135, 206, 235),
        "rainy.png": (70, 70, 70),
        "cloudy.png": (105, 105, 105),
        "snowy.png": (176, 196, 222),
        "stormy.png": (25, 25, 25)
    }
    
    for filename, color in backgrounds.items():
        surface = pygame.Surface((800, 600))
        surface.fill(color)
        filepath = os.path.join("assets", "backgrounds", filename)
        pygame.image.save(surface, filepath)
        print(f"Created background: {filepath}")
    
    # Create simple sprite assets
    sprites = {
        "raindrop.png": (100, 150, 255),
        "cloud.png": (200, 200, 200),
        "snowflake.png": (255, 255, 255)
    }
    
    for filename, color in sprites.items():
        surface = pygame.Surface((16, 16), pygame.SRCALPHA)
        pygame.draw.circle(surface, color, (8, 8), 6)
        filepath = os.path.join("assets", "sprites", filename)
        pygame.image.save(surface, filepath)
        print(f"Created sprite: {filepath}")
    
    pygame.quit()

def main():
    """Main setup function"""
    print("Setting up Pixel Weather Clock assets...")
    create_directories()
    create_placeholder_assets()
    print("Asset setup complete!")

if __name__ == "__main__":
    main()
