# 🎯 ConcenCy - Modern Focus Timer

A sleek, web-based Pomodoro timer application built with Streamlit that helps you maintain productivity through focused work sessions and strategic breaks.

![ConcenCy Screenshot](screenshot.png)

## ✨ Features

- 🔥 **Customizable Timers** - Set your preferred work and break durations
- 📊 **Session Tracking** - Monitor your productivity with detailed statistics
- 🌙 **Dual Themes** - Choose between light and dark modes
- 🔄 **Auto-Start** - Automatically begin the next session when one completes
- 🌐 **Web Interface** - Accessible from any browser, no installation hassle
- 📱 **Responsive Design** - Works perfectly on desktop, tablet, and mobile
- 💾 **Session Persistence** - Your settings and stats are automatically saved
- 🎉 **Visual Feedback** - Celebrations when you complete sessions

## 🚀 Quick Start

### Option 1: Run Directly (Recommended for Development)

```bash
# Clone the repository
git clone https://github.com/yourusername/concen-cy.git
cd concen-cy

# Install dependencies
pip install streamlit

# Run the application
streamlit run app.py
```

The app will automatically open in your default browser at `http://localhost:8501`

### Option 2: Install as Debian Package

```bash
# Build the package
chmod +x build.sh
./build.sh

# Install the package
sudo dpkg -i concen-cy_1.0.0_amd64.deb

# Launch from applications menu or terminal
concen-cy
```

## 📋 Requirements

- **Python 3.7+**
- **Streamlit 1.28.0+**
- **Web Browser** (Chrome, Firefox, Safari, Edge)

### System Dependencies (for .deb package)

- `python3`
- `python3-pip`
- `xdg-utils` (for opening browser)

## 🎮 Usage

1. **Set Your Timers**: Use the sliders to customize work and break durations
2. **Start Focus Session**: Click the START button to begin your focus session
3. **Take Breaks**: The timer automatically switches to break mode when work is complete
4. **Track Progress**: View your session statistics at the bottom of the page
5. **Customize Experience**: Toggle dark mode and auto-start options

### Keyboard Navigation

- **Spacebar**: Start/Pause timer (when focused on start button)
- **R**: Reset timer (when focused on reset button)

## 🛠️ Development

### Project Structure

```
concen-cy/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── build.sh           # Debian package builder
├── config.json        # User configuration (auto-generated)
├── icon.png           # Application icon
└── README.md          # This file
```

### Building from Source

```bash
# Clone and navigate
git clone https://github.com/yourusername/concen-cy.git
cd concen-cy

# Test the application
streamlit run app.py

# Build .deb package
./build.sh
```

### Configuration

The app automatically creates a `config.json` file to store:

- Timer durations
- Theme preferences
- Auto-start settings
- Session statistics

Example `config.json`:

```json
{
    "work_duration": 25,
    "break_duration": 5,
    "auto_start": true,
    "theme": "light",
    "work_sessions_completed": 12,
    "break_sessions_completed": 11,
    "total_work_time": 1800,
    "total_break_time": 550
}
```

## 📦 Installation Options

### Debian/Ubuntu Systems

```bash
# Download and install the .deb package
sudo dpkg -i concen-cy_1.0.0_amd64.deb

# Fix any dependency issues
sudo apt-get install -f
```

### Manual Installation

```bash
# Install Python dependencies
pip install -r requirements.txt

# Run the application
streamlit run app.py
```

### Docker (Optional)

```bash
# Build Docker image
docker build -t concen-cy .

# Run container
docker run -p 8501:8501 concen-cy
```

## 🔧 Configuration

### Environment Variables

- `STREAMLIT_SERVER_PORT`: Change the default port (default: 8501)
- `STREAMLIT_SERVER_HEADLESS`: Run without browser auto-open (default: false)

### Command Line Options

```bash
# Run on different port
streamlit run app.py --server.port 8502

# Run in headless mode
streamlit run app.py --server.headless=true
```

## 🚨 Troubleshooting

### Common Issues

**App doesn't open in browser:**

```bash
# Manually open browser to
http://localhost:8501
```

**Permission denied error:**

```bash
chmod +x build.sh
```

**Python dependencies missing:**

```bash
pip install --upgrade streamlit
```

**Port already in use:**

```bash
# Kill existing Streamlit processes
pkill -f "streamlit run"

# Or use a different port
streamlit run app.py --server.port 8502
```

### Uninstallation

**Remove .deb package:**

```bash
sudo apt-get remove concen-cy
```

**Clean manual installation:**

```bash
rm -rf concen-cy/
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Guidelines

- Follow PEP 8 style guidelines
- Add comments for complex logic
- Test the application before submitting PRs
- Update documentation for new features

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built with [Streamlit](https://streamlit.io/) - Amazing Python web framework
- Inspired by the [Pomodoro Technique®](https://francescocirillo.com/pages/pomodoro-technique)
- Icons from [Emoji](https://emojipedia.org/)

## 📞 Support

- 🐛 **Bug Reports**: [GitHub Issues](https://github.com/yourusername/concen-cy/issues)
- 💡 **Feature Requests**: [GitHub Discussions](https://github.com/yourusername/concen-cy/discussions)
- 📧 **Email**: contact@concen-cy.app

---

**Happy focusing! 🎯**

*Made with ❤️ for productive developers*
