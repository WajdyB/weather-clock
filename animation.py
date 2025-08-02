"""
Animation Manager
Handles weather-based background animations and effects
"""

import pygame
import random
import math
from datetime import datetime

class Particle:
    """Base particle class for weather effects"""
    def __init__(self, x, y, vx=0, vy=0, color=(255, 255, 255), size=2):
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        self.color = color
        self.size = size
        self.life = 1.0
        self.max_life = 1.0
    
    def update(self, dt=1.0):
        self.x += self.vx * dt
        self.y += self.vy * dt
        self.life -= dt * 0.01
    
    def is_alive(self):
        return self.life > 0
    
    def render(self, screen):
        if self.is_alive():
            alpha = int(255 * self.life)
            color = (*self.color[:3], alpha)
            pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), self.size)

class RainDrop(Particle):
    """Rain drop particle"""
    def __init__(self, x, y):
        super().__init__(x, y, random.uniform(-1, 1), random.uniform(3, 8), 
                        (100, 150, 255), random.randint(1, 3))
        self.max_life = random.uniform(3, 6)
        self.life = self.max_life

class SnowFlake(Particle):
    """Snow flake particle"""
    def __init__(self, x, y):
        super().__init__(x, y, random.uniform(-0.5, 0.5), random.uniform(1, 3),
                        (255, 255, 255), random.randint(2, 4))
        self.max_life = random.uniform(5, 10)
        self.life = self.max_life
        self.drift = random.uniform(-0.5, 0.5)
    
    def update(self, dt=1.0):
        super().update(dt)
        self.vx = self.drift + math.sin(self.y * 0.01) * 0.5

class Cloud:
    """Cloud sprite for cloudy weather"""
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.vx = random.uniform(0.2, 0.8)
        self.color = (200, 200, 200, 100)
        self.circles = []
        
        # Generate cloud shape with circles
        for _ in range(random.randint(3, 6)):
            cx = random.uniform(0, width)
            cy = random.uniform(0, height)
            radius = random.uniform(width * 0.2, width * 0.4)
            self.circles.append((cx, cy, radius))
    
    def update(self, screen_width):
        self.x += self.vx
        if self.x > screen_width + self.width:
            self.x = -self.width
    
    def render(self, screen):
        for cx, cy, radius in self.circles:
            x = int(self.x + cx)
            y = int(self.y + cy)
            pygame.draw.circle(screen, self.color[:3], (x, y), int(radius))

class AnimationManager:
    def __init__(self, width, height):
        """Initialize animation manager"""
        self.width = width
        self.height = height
        
        # Particle systems
        self.particles = []
        self.clouds = []
        
        # Animation state
        self.current_weather = 'clear'
        self.animation_time = 0
        
        # Lightning effect
        self.lightning_timer = 0
        self.lightning_active = False
        self.lightning_duration = 0
        
        # Background colors for different weather
        self.bg_colors = {
            'sunny': (135, 206, 235),      # Sky blue
            'clear': (25, 25, 112),        # Midnight blue (night)
            'cloudy': (105, 105, 105),     # Dim gray
            'rainy': (70, 70, 70),         # Dark gray
            'stormy': (25, 25, 25),        # Very dark
            'snowy': (176, 196, 222),      # Light steel blue
            'foggy': (128, 128, 128)       # Gray
        }
        
        # Initialize clouds
        self.init_clouds()
    
    def init_clouds(self):
        """Initialize cloud sprites"""
        for _ in range(3):
            x = random.uniform(-200, self.width)
            y = random.uniform(50, 200)
            width = random.uniform(80, 150)
            height = random.uniform(40, 80)
            self.clouds.append(Cloud(x, y, width, height))
    
    def get_background_color(self, weather_condition):
        """Get background color based on weather and time"""
        hour = datetime.now().hour
        base_color = self.bg_colors.get(weather_condition, self.bg_colors['clear'])
        
        # Adjust for time of day
        if 6 <= hour <= 18:  # Daytime
            if weather_condition == 'clear':
                return self.bg_colors['sunny']
            return base_color
        else:  # Nighttime - make colors darker
            return tuple(max(0, c - 50) for c in base_color)
    
    def update(self, weather_data):
        """Update animations based on weather"""
        if not weather_data:
            return
            
        self.animation_time += 1
        weather_condition = weather_data.get('main', 'Clear').lower()
        
        # Map weather conditions
        if weather_condition in ['clear']:
            hour = datetime.now().hour
            self.current_weather = 'sunny' if 6 <= hour <= 18 else 'clear'
        elif weather_condition in ['clouds']:
            self.current_weather = 'cloudy'
        elif weather_condition in ['rain', 'drizzle']:
            self.current_weather = 'rainy'
        elif weather_condition in ['thunderstorm']:
            self.current_weather = 'stormy'
        elif weather_condition in ['snow']:
            self.current_weather = 'snowy'
        else:
            self.current_weather = 'clear'
        
        # Update existing particles
        self.particles = [p for p in self.particles if p.is_alive()]
        for particle in self.particles:
            particle.update()
            
            # Remove particles that are off screen
            if (particle.y > self.height + 50 or 
                particle.x < -50 or particle.x > self.width + 50):
                particle.life = 0
        
        # Add new particles based on weather
        self.spawn_weather_particles()
        
        # Update clouds
        for cloud in self.clouds:
            cloud.update(self.width)
        
        # Update lightning for storms
        if self.current_weather == 'stormy':
            self.update_lightning()
    
    def spawn_weather_particles(self):
        """Spawn particles based on current weather"""
        if self.current_weather == 'rainy':
            # Spawn rain drops
            if random.random() < 0.3:  # 30% chance each frame
                for _ in range(random.randint(1, 3)):
                    x = random.uniform(-10, self.width + 10)
                    y = random.uniform(-50, -10)
                    self.particles.append(RainDrop(x, y))
        
        elif self.current_weather == 'snowy':
            # Spawn snowflakes
            if random.random() < 0.2:  # 20% chance each frame
                for _ in range(random.randint(1, 2)):
                    x = random.uniform(-10, self.width + 10)
                    y = random.uniform(-50, -10)
                    self.particles.append(SnowFlake(x, y))
        
        elif self.current_weather == 'stormy':
            # Spawn heavy rain
            if random.random() < 0.5:  # 50% chance each frame
                for _ in range(random.randint(2, 5)):
                    x = random.uniform(-10, self.width + 10)
                    y = random.uniform(-50, -10)
                    drop = RainDrop(x, y)
                    drop.vy *= 1.5  # Faster rain
                    self.particles.append(drop)
    
    def update_lightning(self):
        """Update lightning effects for storms"""
        self.lightning_timer += 1
        
        if not self.lightning_active:
            # Random chance to trigger lightning
            if random.random() < 0.002:  # Very rare
                self.lightning_active = True
                self.lightning_duration = random.randint(3, 8)
                self.lightning_timer = 0
        else:
            if self.lightning_timer >= self.lightning_duration:
                self.lightning_active = False
                self.lightning_timer = 0
    
    def render(self, screen, weather_data):
        """Render weather animations"""
        # Background
        bg_color = self.get_background_color(self.current_weather)
        screen.fill(bg_color)
        
        # Lightning flash
        if self.lightning_active and self.current_weather == 'stormy':
            flash_alpha = random.randint(100, 200)
            flash_surface = pygame.Surface((self.width, self.height))
            flash_surface.fill((255, 255, 255))
            flash_surface.set_alpha(flash_alpha)
            screen.blit(flash_surface, (0, 0))
        
        # Render clouds for cloudy/stormy weather
        if self.current_weather in ['cloudy', 'stormy', 'rainy']:
            for cloud in self.clouds:
                cloud.render(screen)
        
        # Render particles
        for particle in self.particles:
            particle.render(screen)
        
        # Sun for sunny weather
        if self.current_weather == 'sunny':
            self.render_sun(screen)
        
        # Stars for clear night
        elif self.current_weather == 'clear':
            self.render_stars(screen)
    
    def render_sun(self, screen):
        """Render animated sun"""
        sun_x = self.width - 100
        sun_y = 80
        sun_radius = 30
        
        # Sun body
        pygame.draw.circle(screen, (255, 255, 0), (sun_x, sun_y), sun_radius)
        
        # Sun rays
        ray_length = 15
        for i in range(8):
            angle = (i * 45 + self.animation_time * 2) * math.pi / 180
            start_x = sun_x + math.cos(angle) * (sun_radius + 5)
            start_y = sun_y + math.sin(angle) * (sun_radius + 5)
            end_x = sun_x + math.cos(angle) * (sun_radius + ray_length)
            end_y = sun_y + math.sin(angle) * (sun_radius + ray_length)
            pygame.draw.line(screen, (255, 255, 0), 
                           (start_x, start_y), (end_x, end_y), 3)
    
    def render_stars(self, screen):
        """Render twinkling stars for night"""
        # Fixed star positions based on animation time
        random.seed(42)  # Fixed seed for consistent star positions
        
        for i in range(20):
            x = random.randint(50, self.width - 50)
            y = random.randint(50, 200)
            
            # Twinkling effect
            twinkle = math.sin((self.animation_time + i * 10) * 0.1)
            alpha = int(128 + 127 * twinkle)
            size = 1 if twinkle < 0 else 2
            
            color = (255, 255, 255)
            pygame.draw.circle(screen, color, (x, y), size)
        
        random.seed()  # Reset seed
