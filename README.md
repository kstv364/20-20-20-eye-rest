# 20-20-20 Eye Rest Reminder

A Windows desktop application that helps you follow the 20-20-20 rule to reduce eye strain. Every 20 minutes, the app reminds you to look at something 20 feet away for 20 seconds.

## Features

- ✅ **Automatic reminders every 20 minutes**
- ✅ **Full-screen overlay that appears on top of all windows**
- ✅ **20-second countdown timer with circular progress indicator**
- ✅ **Manual close button for user control**
- ✅ **System tray icon for easy access and control**
- ✅ **Start automatically with Windows**
- ✅ **Hidden background operation**
- ✅ **Modern, sleek dark theme UI**
- ✅ **Easy manual break triggering**
- ✅ **Timer reset functionality**

## Screenshots

The application features:
- **System Tray Icon**: Eye-shaped icon in your system tray with right-click menu
- **Modern Main Window**: Dark theme with card-based layout and colorful buttons
- **Break Overlay**: Full-screen blue gradient with animated circular countdown
- **Professional Design**: Clean, minimalist aesthetics with hover effects

## Installation & Setup

### Prerequisites
Make sure Python 3.6+ is installed on your system:
- Download from: https://python.org
- During installation, check "Add Python to PATH"

### Quick Start

1. **Install required packages**:
   ```
   pip install pystray Pillow
   ```

2. **Run the application**:
   ```
   python eye_rest_reminder.py
   ```
   OR
   ```
   Double-click: run_eye_rest_reminder.bat
   ```

3. **Look for the system tray icon**: An eye icon will appear in your system tray (bottom-right corner)

### Create Standalone Executable (Optional)

1. **Run the setup script**:
   ```
   python setup.py
   ```
   This will create `EyeRestReminder.exe` in the `dist` folder

## Usage

### System Tray Control

The app runs with a **system tray icon** (eye icon) in your taskbar. **Right-click the icon** for options:

- **🔍 Show Window** - Display the main control window
- **👁️ Hide Window** - Hide the main control window  
- **⚡ Take Break Now** - Trigger an immediate break reminder
- **🔄 Reset Timer** - Reset the 20-minute countdown
- **⚙️ Settings** - Open the main window for settings
- **✕ Exit** - Completely stop the application

### First Time Setup

1. **Start the application** using one of the methods above
2. **Find the eye icon** in your system tray (bottom-right corner)
3. **Right-click the tray icon** → Settings to open main window
4. **Enable auto-start** (recommended):
   - Check "🚀 Start with Windows" option
   - This ensures the app starts when you boot your computer

### Daily Usage

- **The app runs silently in the background**
- **Every 20 minutes**, a full-screen reminder appears
- **Look at something 20 feet away** for the duration shown
- **Watch the circular countdown** or click "✕ Close Break" to dismiss early
- **Use the system tray icon** to control the app anytime

## Easy Exit Methods

### 1. System Tray (Recommended)
- **Right-click the eye icon** in system tray
- **Click "✕ Exit"**

### 2. Main Window
- **Right-click tray icon** → Show Window
- **Click "✕ Exit Application"** button

### 3. Task Manager (Emergency)
- **Ctrl + Shift + Esc** → Task Manager
- **Find "python.exe"** → End Task

## How It Works

### The 20-20-20 Rule
The 20-20-20 rule is a simple eye care practice:
- Every **20 minutes**
- Look at something **20 feet away**
- For **20 seconds**

This helps reduce:
- Digital eye strain
- Dry eyes
- Blurred vision
- Headaches
- Neck and shoulder tension

### Technical Details

- **Language**: Python 3
- **GUI Framework**: tkinter (built into Python)
- **Platform**: Windows (uses Windows Registry for auto-start)
- **Dependencies**: None (uses only Python standard library)
- **Memory Usage**: Very low (~10-20MB)
- **CPU Usage**: Minimal background processing

## File Structure

```
20-20-20 app/
├── eye_rest_reminder.py      # Main application
├── run_eye_rest_reminder.bat # Windows batch launcher
├── setup.py                  # Creates standalone executable
├── requirements.txt          # Dependencies info
└── README.md                 # This file
```

## Customization

You can modify these settings in `eye_rest_reminder.py`:

```python
# Change reminder interval (currently 20 minutes)
self.reminder_interval = 20 * 60  # seconds

# Change break duration (currently 20 seconds)  
self.break_duration = 20  # seconds
```

## Troubleshooting

### Application Won't Start
1. **Check Python installation**: `python --version`
2. **Try different Python commands**:
   - `python eye_rest_reminder.py`
   - `py eye_rest_reminder.py`
   - `python3 eye_rest_reminder.py`

### Auto-Start Not Working
1. **Run as Administrator** once to set registry keys
2. **Manually add to startup**:
   - Press `Win + R`, type `shell:startup`
   - Copy the batch file or exe to this folder

### Break Overlay Not Appearing
1. **Check if app is running**: Look for Python process in Task Manager
2. **Trigger manual break**: Use "Take Break Now" button
3. **Restart application**

### Can't Close Break Overlay
- **Click the "Close Break" button**
- **Wait for 20-second timer to finish**
- **Alt + F4** as last resort

## Advanced Usage

### Running as Windows Service
For advanced users, you can run this as a Windows service using tools like `nssm` (Non-Sucking Service Manager).

### Multiple Monitors
The overlay will appear on the primary monitor. For multi-monitor setups, you might want to modify the code to handle all screens.

### Custom Break Messages
You can modify the instructions array in the `show_break_overlay()` method to customize the break messages.

## Contributing

Feel free to modify and improve this application! Some ideas for enhancements:

- System tray icon
- Sound notifications
- Different break types (micro-breaks, long breaks)
- Statistics tracking
- Multiple monitor support
- Custom break messages
- Dark/light theme options

## License

This is free and open-source software. Use and modify as needed.

## Health Disclaimer

This application is a reminder tool only. For persistent eye problems or concerns, please consult with an eye care professional.
