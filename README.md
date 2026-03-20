# Mouse Jiggler

![Homer Simpson Drinking Bird](homer_bird.gif)

> *Inspired by Homer Simpson's ingenious solution at the Springfield Nuclear Power Plant*

A lightweight Windows utility to keep your screen awake by moving your mouse in small circles every 10 seconds.

## Features

- **Silent operation** - Runs in background with no console window
- **Native Windows API** - Uses ctypes for direct Windows API calls (no external dependencies)
- **Small footprint** - Single executable with minimal size
- **Simple to use** - Just run it and forget it

## How It Works

The program moves your mouse in a small circle (50 pixel radius) every 10 seconds, preventing Windows from detecting inactivity and turning off your screen or going to sleep.

## Building

### Requirements
- Python 3.6+
- PyInstaller

### Build Steps

1. Install PyInstaller:
   ```bash
   pip install pyinstaller
   ```

2. Build the executable:
   ```bash
   pyinstaller --onefile --noconsole --name MouseJiggler mouse_jiggler_v2.py
   ```

3. Find your executable in `dist/MouseJiggler.exe`

## Usage

Simply double-click `MouseJiggler.exe` to start. The program will:
- Move your mouse in a small circle every 10 seconds
- Run silently in the background
- Keep your screen awake

To stop the program, use Task Manager (`Ctrl+Shift+Esc`) and end the `MouseJiggler.exe` process.

## Debug Version

If you need to troubleshoot, build the debug version:
```bash
pyinstaller --onefile --console --name MouseJigglerDebug mouse_jiggler_native_debug.py
```

This will show console output with status messages and error details.

## Safety

- **Failsafe**: Move mouse to top-left corner of screen to emergency-stop
- **Non-destructive**: Only moves mouse, doesn't modify any files
- **Open source**: Full code transparency

## Why This Exists

I built this because I needed a simple, reliable way to keep my screen awake during long tasks without installing sketchy software or changing system power settings. Existing solutions were either too complex, had too many dependencies, or triggered unnecessary antivirus warnings.

## License

MIT License - Feel free to use and modify as needed.
