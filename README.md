# Concen-cy

A modern, minimalist focus timer application built with PyQt6. Concen-cy helps you maintain productivity using the Pomodoro Technique with customizable work and break intervals.

## Features

- **Customizable Timers**: Set work duration (1-120 minutes) and break duration (1-60 minutes)
- **Vertical Sliders**: Intuitive slider controls with manual input fields
- **Session Tracking**: Monitor completed sessions and total time spent
- **Sound Alerts**: Optional 10-second audio notifications when cycles end
- **Auto-start**: Automatically begin the next cycle
- **Theme Toggle**: Switch between light and dark modes
- **System Tray**: Minimize to system tray functionality
- **Reset Function**: Reset timer and session statistics
- **Resizable Window**: Drag corners to resize to your preferred size

## Installation

### Prerequisites

- Python 3.8 or higher
- PyQt6

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run from Source

```bash
python main.py
```

## Building Executables

### For Linux/macOS:

```bash
chmod +x build.sh
./build.sh
```

### For Windows:

```batch
build.bat
```

### Manual Build:

```bash
pip install pyinstaller
pyinstaller --clean focus-timer.spec
```

## Output

After building, you'll find the executable in:

- **Linux/Windows**: `dist/concen-cy/concen-cy`
- **macOS**: `dist/concen-cy.app`

## Usage

1. **Set Durations**: Use the vertical sliders or input fields to set your preferred work and break durations
2. **Start Timer**: Click the START button to begin your focus session
3. **Monitor Progress**: Watch the large timer display and track your session statistics
4. **Pause/Resume**: Use the PAUSE button to temporarily stop the timer
5. **Reset**: Use the RESET button to clear the timer and session stats
6. **Auto-cycle**: Enable "Auto-start next cycle" for seamless transitions
7. **Themes**: Toggle between light and dark themes for your preference

## File Structure

```
concen-cy/
├── main.py                 # Application entry point
├── ui_main.py             # Main UI and application logic
├── config.json            # Configuration settings
├── focus-timer.spec       # PyInstaller configuration
├── build.sh              # Build script (Linux/macOS)
├── build.bat             # Build script (Windows)
├── requirements.txt      # Python dependencies
├── README.md            # This file
├── .gitignore          # Git ignore rules
├── sounds/             # Audio files (optional)
│   ├── work_end.wav
│   └── break_end.wav
└── icon.png           # Application icon
```

## Configuration

The app saves settings in `config.json`:

- Work and break durations
- Theme preference (light/dark)
- Auto-start option

## Sound Files

Place optional sound files in the `sounds/` directory:

- `work_end.wav` - Plays when work session ends
- `break_end.wav` - Plays when break session ends

The app works without sound files - they're completely optional.

## System Requirements

- **Windows**: Windows 10 or later
- **macOS**: macOS 10.14 or later
- **Linux**: Most modern distributions with X11 support

## License

This project is open source. Feel free to modify and distribute.

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.
