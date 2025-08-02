"""
Clock Renderer
Handles time display and weather information overlay
"""

import pygame
import os
from datetime import datetime

class ClockRenderer:
    def __init__(self, width, height):
        """Initialize clock renderer"""
        self.width = width
        self.height = height
        
        # Load fonts
        self.load_fonts()
        
        # Colors
        self.time_color = (255, 255, 255)
        self.weather_color = (200, 200, 200)
        self.shadow_color = (0, 0, 0)
        
        # Positions
        self.time_pos = (width // 2, height // 2)
        self.weather_pos = (width // 2, height // 2 + 80)
        self.city_pos = (width // 2, height - 60)
        
        # Current data
        self.current_time = datetime.now()
        self.weather_data = None
    
    def load_fonts(self):
        """Load pixel-style fonts"""
        try:
            # Try to load a pixel font (you can download one or use system font)
            font_path = os.path.join("assets", "fonts", "pixel.ttf")
            if os.path.exists(font_path):
                self.time_font = pygame.font.Font(font_path, 72)
                self.weather_font = pygame.font.Font(font_path, 24)
                self.city_font = pygame.font.Font(font_path, 18)
            else:
                # Fallback to system fonts
                self.time_font = pygame.font.Font(None, 72)
                self.weather_font = pygame.font.Font(None, 32)
                self.city_font = pygame.font.Font(None, 24)
        except Exception as e:
            print(f"Font loading error: {e}")
            # Use default font
            self.time_font = pygame.font.Font(None, 72)
            self.weather_font = pygame.font.Font(None, 32)
            self.city_font = pygame.font.Font(None, 24)
    
    def update(self, current_time, weather_data):
        """Update clock with current time and weather"""
        self.current_time = current_time
        self.weather_data = weather_data
    
    def render_text_with_shadow(self, screen, text, font, color, shadow_color, pos, offset=2):
        """Render text with shadow for better visibility"""
        # Render shadow
        shadow_surface = font.render(text, True, shadow_color)
        shadow_rect = shadow_surface.get_rect(center=(pos[0] + offset, pos[1] + offset))
        screen.blit(shadow_surface, shadow_rect)
        
        # Render main text
        text_surface = font.render(text, True, color)
        text_rect = text_surface.get_rect(center=pos)
        screen.blit(text_surface, text_rect)
    
    def render(self, screen):
        """Render clock and weather information"""
        # Format time
        time_str = self.current_time.strftime("%H:%M:%S")
        date_str = self.current_time.strftime("%A, %B %d, %Y")
        
        # Render time (main display)
        self.render_text_with_shadow(
            screen, time_str, self.time_font, 
            self.time_color, self.shadow_color, self.time_pos, 3
        )
        
        # Render date
        date_pos = (self.time_pos[0], self.time_pos[1] + 50)
        self.render_text_with_shadow(
            screen, date_str, self.city_font,
            self.weather_color, self.shadow_color, date_pos, 1
        )
        
        # Render weather information
        if self.weather_data:
            # Temperature and condition
            temp_str = f"{self.weather_data['temp']}°C"
            condition_str = self.weather_data['description'].title()
            weather_str = f"{temp_str} - {condition_str}"
            
            self.render_text_with_shadow(
                screen, weather_str, self.weather_font,
                self.weather_color, self.shadow_color, self.weather_pos, 2
            )
            
            # City name
            city_str = f"📍 {self.weather_data['city']}"
            self.render_text_with_shadow(
                screen, city_str, self.city_font,
                self.weather_color, self.shadow_color, self.city_pos, 1
            )
            
            # Additional weather info
            humidity_str = f"Humidity: {self.weather_data['humidity']}%"
            feels_like_str = f"Feels like: {self.weather_data['feels_like']}°C"
            
            info_y = self.weather_pos[1] + 40
            self.render_text_with_shadow(
                screen, humidity_str, self.city_font,
                (180, 180, 180), self.shadow_color, 
                (self.width // 2, info_y), 1
            )
            
            self.render_text_with_shadow(
                screen, feels_like_str, self.city_font,
                (180, 180, 180), self.shadow_color,
                (self.width // 2, info_y + 25), 1
            )
        
        # Render weather icon (simple emoji-style)
        if self.weather_data:
            icon = self.get_weather_icon(self.weather_data['main'])
            icon_pos = (self.time_pos[0] - 150, self.weather_pos[1])
            
            icon_surface = self.weather_font.render(icon, True, (255, 255, 255))
            icon_rect = icon_surface.get_rect(center=icon_pos)
            screen.blit(icon_surface, icon_rect)
    
    def get_weather_icon(self, weather_main):
        """Get emoji icon for weather condition"""
        icons = {
            'Clear': '☀️',
            'Clouds': '☁️',
            'Rain': '🌧️',
            'Drizzle': '🌦️',
            'Thunderstorm': '⛈️',
            'Snow': '❄️',
            'Mist': '🌫️',
            'Fog': '🌫️',
            'Haze': '🌫️'
        }
        return icons.get(weather_main, '🌤️')
