#!/usr/bin/env python3
"""
Pixel Weather Clock - Main Entry Point
A retro pixel-style animated clock that changes based on current weather
"""

import pygame
import sys
import argparse
from datetime import datetime
import threading
import time

from weather import WeatherManager
from animation import AnimationManager
from clock import ClockRenderer
from export_gif import GIFExporter

class PixelWeatherClock:
    def __init__(self, width=800, height=600, city=None, export_gif=False):
        """Initialize the Pixel Weather Clock application"""
        pygame.init()
        
        # Display settings
        self.width = width
        self.height = height
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("Pixel Weather Clock")
        
        # Core components
        self.weather_manager = WeatherManager(city)
        self.animation_manager = AnimationManager(width, height)
        self.clock_renderer = ClockRenderer(width, height)
        
        # GIF export
        self.gif_exporter = GIFExporter() if export_gif else None
        self.export_gif = export_gif
        self.gif_frames = []
        self.gif_frame_count = 0
        self.max_gif_frames = 300  # 10 seconds at 30 FPS
        
        # Timing
        self.clock = pygame.time.Clock()
        self.fps = 30
        
        # Weather update thread
        self.weather_thread = None
        self.running = True
        
        # Start weather updates
        self.start_weather_updates()
        
    def start_weather_updates(self):
        """Start background weather updates"""
        def update_weather():
            while self.running:
                try:
                    self.weather_manager.update_weather()
                    # Update every 5 minutes
                    time.sleep(300)
                except Exception as e:
                    print(f"Weather update error: {e}")
                    time.sleep(60)  # Retry in 1 minute on error
        
        self.weather_thread = threading.Thread(target=update_weather, daemon=True)
        self.weather_thread.start()
    
    def handle_events(self):
        """Handle pygame events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return False
                elif event.key == pygame.K_r:
                    # Force weather refresh
                    threading.Thread(
                        target=self.weather_manager.update_weather, 
                        daemon=True
                    ).start()
                elif event.key == pygame.K_g and self.gif_exporter:
                    # Start/stop GIF recording
                    if not self.export_gif:
                        self.export_gif = True
                        self.gif_frames = []
                        self.gif_frame_count = 0
                        print("Started GIF recording...")
                    else:
                        self.export_gif_now()
        return True
    
    def export_gif_now(self):
        """Export current GIF frames"""
        if self.gif_frames and self.gif_exporter:
            filename = f"pixel_weather_clock_{datetime.now().strftime('%Y%m%d_%H%M%S')}.gif"
            self.gif_exporter.export_frames(self.gif_frames, filename)
            print(f"GIF exported as {filename}")
            self.export_gif = False
            self.gif_frames = []
    
    def update(self):
        """Update all components"""
        current_time = datetime.now()
        weather_data = self.weather_manager.get_current_weather()
        
        # Update animations based on weather
        self.animation_manager.update(weather_data)
        
        # Update clock
        self.clock_renderer.update(current_time, weather_data)
    
    def render(self):
        """Render the current frame"""
        # Clear screen
        self.screen.fill((0, 0, 0))
        
        # Get current weather for rendering
        weather_data = self.weather_manager.get_current_weather()
        
        # Render animated background
        self.animation_manager.render(self.screen, weather_data)
        
        # Render clock overlay
        self.clock_renderer.render(self.screen)
        
        # Capture frame for GIF if recording
        if self.export_gif and self.gif_frame_count < self.max_gif_frames:
            frame_surface = self.screen.copy()
            self.gif_frames.append(frame_surface)
            self.gif_frame_count += 1
            
            if self.gif_frame_count >= self.max_gif_frames:
                self.export_gif_now()
        
        # Update display
        pygame.display.flip()
    
    def run(self):
        """Main game loop"""
        print("Pixel Weather Clock started!")
        print("Controls:")
        print("  ESC - Exit")
        print("  R - Refresh weather")
        if self.gif_exporter:
            print("  G - Start/Stop GIF recording")
        
        try:
            while self.running:
                # Handle events
                if not self.handle_events():
                    break
                
                # Update
                self.update()
                
                # Render
                self.render()
                
                # Maintain FPS
                self.clock.tick(self.fps)
                
        except KeyboardInterrupt:
            print("\nShutting down...")
        finally:
            self.cleanup()
    
    def cleanup(self):
        """Clean up resources"""
        self.running = False
        if self.weather_thread:
            self.weather_thread.join(timeout=1)
        pygame.quit()

def main():
    """Main function with command line argument parsing"""
    parser = argparse.ArgumentParser(description="Pixel Weather Clock")
    parser.add_argument("--city", type=str, help="City name for weather data")
    parser.add_argument("--width", type=int, default=800, help="Window width")
    parser.add_argument("--height", type=int, default=600, help="Window height")
    parser.add_argument("--export-gif", action="store_true", help="Enable GIF export functionality")
    
    args = parser.parse_args()
    
    try:
        app = PixelWeatherClock(
            width=args.width,
            height=args.height,
            city=args.city,
            export_gif=args.export_gif
        )
        app.run()
    except Exception as e:
        print(f"Error starting application: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
