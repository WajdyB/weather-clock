# 🌦️ Pixel Weather Clock

A retro pixel-style animated desktop clock that changes based on real-time weather conditions in your location.

![Pixel Weather Clock Demo](https://via.placeholder.com/800x400/135206235/FFFFFF?text=Pixel+Weather+Clock)

## ✨ Features

- **Live Clock Display**: Real-time clock with retro pixel styling
- **Weather Integration**: Fetches live weather data from OpenWeatherMap API
- **Animated Backgrounds**: Dynamic weather-based animations:
  - ☀️ **Sunny**: Animated sun with rays
  - ☁️ **Cloudy**: Moving cloud formations  
  - 🌧️ **Rainy**: Falling raindrops
  - ⛈️ **Stormy**: Heavy rain with lightning flashes
  - ❄️ **Snowy**: Gentle falling snowflakes
  - 🌫️ **Foggy**: Misty atmosphere
- **GIF Export**: Record and export animations as GIF files
- **Auto Location**: Automatic location detection via IP geolocation
- **Demo Mode**: Works without API key using cycling demo weather

## 🚀 Installation

### Prerequisites

- Python 3.11 or higher
- pip package manager

### Setup

1. **Clone or download the project files**

2. **Install dependencies**:
   \`\`\`bash
   pip install -r requirements.txt
   \`\`\`

3. **Set up assets** (optional):
   \`\`\`bash
   python scripts/setup_assets.py
   \`\`\`

4. **Get OpenWeatherMap API Key** (optional but recommended):
   - Sign up at [OpenWeatherMap](https://openweathermap.org/api)
   - Get your free API key
   - **Option A**: Set environment variable:
     \`\`\`bash
     export OPENWEATHER_API_KEY="your_api_key_here"
     \`\`\`
   - **Option B**: Copy `config_template.py` to `config.py` and add your API key:
     \`\`\`bash
     cp config_template.py config.py
     \`\`\`
     Then edit `config.py`:
     \`\`\`python
     OPENWEATHER_API_KEY = "your_api_key_here"
     \`\`\`

## 🎮 Usage

### Basic Usage

\`\`\`bash
python main.py
\`\`\`

### Command Line Options

\`\`\`bash
# Specify city manually
python main.py --city "New York"

# Custom window size
python main.py --width 1024 --height 768

# Enable GIF export functionality
python main.py --export-gif

# Combine options
python main.py --city "Tokyo" --export-gif --width 1200 --height 800
\`\`\`

### Controls

- **ESC**: Exit application
- **R**: Force refresh weather data
- **G**: Start/Stop GIF recording (if --export-gif enabled)

## 🎨 Weather Animations

The clock displays different animations based on current weather:

| Weather | Animation | Description |
|---------|-----------|-------------|
| Clear/Sunny | ☀️ | Animated sun with rotating rays |
| Cloudy | ☁️ | Drifting cloud formations |
| Rain | 🌧️ | Falling blue raindrops |
| Thunderstorm | ⛈️ | Heavy rain with lightning flashes |
| Snow | ❄️ | Gentle white snowflakes |
| Fog/Mist | 🌫️ | Atmospheric haze effect |

## 📁 Project Structure

\`\`\`
pixel-weather-clock/
├── main.py              # Main application entry point
├── weather.py           # Weather API handler
├── animation.py         # Weather-based animations
├── clock.py             # Clock display and rendering
├── export_gif.py        # GIF export functionality
├── config_template.py   # Configuration template (copy to config.py)
├── requirements.txt     # Python dependencies
├── README.md           # This file
├── scripts/
│   └── setup_assets.py # Asset creation script
├── assets/             # Asset files (created by setup)
│   ├── backgrounds/    # Weather background images
│   ├── sprites/        # Particle sprites
│   └── fonts/          # Pixel fonts (optional)
└── exports/            # Exported GIF files
\`\`\`

## ⚙️ Configuration

### Environment Variables

- `OPENWEATHER_API_KEY`: Your OpenWeatherMap API key
  - If not set, the app runs in demo mode with cycling weather conditions

### Demo Mode

Without an API key, the application runs in demo mode:
- Cycles through different weather conditions every hour
- Uses placeholder city name
- All animations work normally
- Perfect for testing and development

## 🎯 Technical Details

### Performance
- Runs at 30 FPS for smooth animations
- Efficient particle system with automatic cleanup
- Weather data cached for 5 minutes to reduce API calls
- Threaded weather updates to prevent UI freezing

### Weather API
- Uses OpenWeatherMap Current Weather API
- Automatic IP-based location detection
- Fallback to demo data if API unavailable
- Metric units (Celsius) by default

### Graphics
- Built with Pygame for cross-platform compatibility
- Pixel-perfect animations and effects
- Responsive design that scales to window size
- Retro aesthetic with modern smooth animations

## 🔧 Troubleshooting

### Common Issues

1. **"ModuleNotFoundError: No module named 'pygame'"**
   \`\`\`bash
   pip install pygame
   \`\`\`

2. **Weather not updating**
   - Check your internet connection
   - Verify API key is set correctly
   - App will use demo mode if API fails

3. **GIF export not working**
   \`\`\`bash
   pip install Pillow
   \`\`\`

4. **Font rendering issues**
   - App uses system fonts as fallback
   - Place pixel fonts in `assets/fonts/pixel.ttf` for best results

### Performance Tips

- Lower FPS for older systems by modifying `self.fps` in `main.py`
- Reduce particle count in `animation.py` for better performance
- Use smaller window sizes on low-end hardware

## 🎨 Customization

### Adding New Weather Effects

1. Edit `animation.py`
2. Add new particle types or effects
3. Update weather condition mapping in `get_weather_condition()`

### Changing Colors/Themes

1. Modify `bg_colors` dictionary in `AnimationManager`
2. Update particle colors in respective classes
3. Adjust clock colors in `ClockRenderer`

### Custom Fonts

1. Download pixel-style TTF fonts
2. Place in `assets/fonts/pixel.ttf`
3. Restart application

## 📄 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests
- Improve documentation

## 🙏 Acknowledgments

- OpenWeatherMap for weather data API
- Pygame community for excellent documentation
- Pixel art community for inspiration

---

**Enjoy your retro weather clock! 🕐🌦️**
