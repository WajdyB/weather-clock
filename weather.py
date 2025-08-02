"""
Weather API Handler
Manages fetching and caching weather data from OpenWeatherMap API
"""

import requests
import json
import time
from datetime import datetime, timedelta
import os

try:
    from config import OPENWEATHER_API_KEY
except ImportError:
    OPENWEATHER_API_KEY = os.getenv('OPENWEATHER_API_KEY', 'demo_key')

class WeatherManager:
    def __init__(self, city=None):
        """Initialize weather manager"""
        # OpenWeatherMap API (free tier)
        self.api_key = OPENWEATHER_API_KEY
        self.base_url = "http://api.openweathermap.org/data/2.5/weather"
        
        # Location
        self.city = city or self.get_location_by_ip()
        
        # Cache
        self.weather_data = None
        self.last_update = None
        self.cache_duration = timedelta(minutes=5)
        
        # Default weather for fallback
        self.default_weather = {
            'main': 'Clear',
            'description': 'clear sky',
            'temp': 20,
            'feels_like': 20,
            'humidity': 50,
            'city': self.city or 'Unknown'
        }
        
        # Initial weather fetch
        self.update_weather()
    
    def get_location_by_ip(self):
        """Get approximate location using IP geolocation"""
        try:
            response = requests.get('http://ipapi.co/json/', timeout=5)
            if response.status_code == 200:
                data = response.json()
                return data.get('city', 'London')
        except Exception as e:
            print(f"IP geolocation failed: {e}")
        return 'London'  # Default fallback
    
    def fetch_weather_data(self):
        """Fetch weather data from API"""
        if not self.city:
            return None
            
        try:
            # Use demo data if no API key
            if self.api_key == 'demo_key':
                return self.get_demo_weather()
            
            params = {
                'q': self.city,
                'appid': self.api_key,
                'units': 'metric'
            }
            
            response = requests.get(self.base_url, params=params, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                return {
                    'main': data['weather'][0]['main'],
                    'description': data['weather'][0]['description'],
                    'temp': round(data['main']['temp']),
                    'feels_like': round(data['main']['feels_like']),
                    'humidity': data['main']['humidity'],
                    'city': data['name']
                }
            else:
                print(f"Weather API error: {response.status_code}")
                
        except requests.exceptions.RequestException as e:
            print(f"Network error fetching weather: {e}")
        except Exception as e:
            print(f"Error parsing weather data: {e}")
            
        return None
    
    def get_demo_weather(self):
        """Return demo weather data that cycles through different conditions"""
        # Cycle through different weather conditions for demo
        hour = datetime.now().hour
        conditions = [
            {'main': 'Clear', 'description': 'clear sky', 'temp': 22},
            {'main': 'Clouds', 'description': 'few clouds', 'temp': 18},
            {'main': 'Rain', 'description': 'light rain', 'temp': 15},
            {'main': 'Thunderstorm', 'description': 'thunderstorm', 'temp': 16},
            {'main': 'Snow', 'description': 'light snow', 'temp': -2},
        ]
        
        condition = conditions[hour % len(conditions)]
        return {
            **condition,
            'feels_like': condition['temp'] - 2,
            'humidity': 65,
            'city': self.city or 'Demo City'
        }
    
    def update_weather(self):
        """Update weather data if cache is expired"""
        now = datetime.now()
        
        if (self.last_update is None or 
            now - self.last_update > self.cache_duration):
            
            print(f"Fetching weather for {self.city}...")
            new_data = self.fetch_weather_data()
            
            if new_data:
                self.weather_data = new_data
                self.last_update = now
                print(f"Weather updated: {new_data['main']} - {new_data['temp']}°C")
            else:
                print("Using cached or default weather data")
    
    def get_current_weather(self):
        """Get current weather data"""
        if self.weather_data:
            return self.weather_data
        return self.default_weather
    
    def get_weather_condition(self):
        """Get simplified weather condition for animations"""
        weather = self.get_current_weather()
        main_condition = weather['main'].lower()
        
        # Map API conditions to animation types
        if main_condition in ['clear']:
            return 'sunny'
        elif main_condition in ['clouds']:
            return 'cloudy'
        elif main_condition in ['rain', 'drizzle']:
            return 'rainy'
        elif main_condition in ['thunderstorm']:
            return 'stormy'
        elif main_condition in ['snow']:
            return 'snowy'
        elif main_condition in ['mist', 'fog', 'haze']:
            return 'foggy'
        else:
            return 'clear'
