# Smart Glasses UI

A simple pygame-based user interface for smart glasses with a transparent display (640x480).

## Features

- **Digital Clock**: Shows current time and date in the top-right corner
- **Weather Display**: Shows temperature and weather conditions in the top-left corner (currently mock data)
- **Animated Graphic**: Pulsing circle with orbiting dots in the center
- **Black Background**: Appears transparent on smart glasses display

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the application:
```bash
python smart_glasses_ui.py
```

Press `ESC` or `Q` to quit.

## Customization

### Adding Real Weather Data

To integrate real weather data, modify the `SmartGlassesUI.__init__()` method or add a method to fetch weather from an API (e.g., OpenWeatherMap):

```python
def update_weather(self):
    # Add your weather API call here
    # Example: OpenWeatherMap, Weather API, etc.
    pass
```

### Changing Colors

Modify the color constants at the top of the file:
```python
CYAN = (0, 255, 255)
YELLOW = (255, 255, 0)
ORANGE = (255, 165, 0)
# etc.
```

### Adjusting Display Size

Modify the display constants:
```python
SCREEN_WIDTH = 640
SCREEN_HEIGHT = 480
```

## Raspberry Pi Deployment

When deploying to Raspberry Pi:

1. Install pygame on Raspberry Pi:
```bash
sudo apt-get update
sudo apt-get install python3-pygame
```

2. Transfer the files to your Raspberry Pi
3. Run the script

For framebuffer mode (no X server), you may need to set the SDL video driver:
```bash
SDL_VIDEODRIVER=fbcon python smart_glasses_ui.py
```

## Notes

- The black background will appear transparent on your smart glasses display
- The UI is designed for a 640x480 color display
- The graphic animation runs at 30 FPS for smooth performance on Raspberry Pi

