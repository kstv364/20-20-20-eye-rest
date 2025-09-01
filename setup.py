#!/usr/bin/env python3
"""
Setup script for creating a standalone executable of the 20-20-20 Eye Rest Reminder
"""

import subprocess
import sys
import os

def install_pyinstaller():
    """Install PyInstaller for creating executable"""
    print("Installing PyInstaller...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])
        print("PyInstaller installed successfully!")
        return True
    except subprocess.CalledProcessError:
        print("Failed to install PyInstaller")
        return False

def create_executable():
    """Create standalone executable"""
    print("Creating standalone executable...")
    
    # PyInstaller command
    cmd = [
        "pyinstaller",
        "--onefile",                    # Create single executable file
        "--windowed",                   # No console window
        "--name=EyeRestReminder",       # Executable name
        "--icon=NONE",                  # No icon (can add later)
        "eye_rest_reminder.py"
    ]
    
    try:
        subprocess.check_call(cmd)
        print("\nExecutable created successfully!")
        print("You can find it in the 'dist' folder as 'EyeRestReminder.exe'")
        return True
    except subprocess.CalledProcessError:
        print("Failed to create executable")
        return False

def main():
    """Main setup function"""
    print("20-20-20 Eye Rest Reminder Setup")
    print("=" * 40)
    
    # Check if PyInstaller is installed
    try:
        import PyInstaller
        print("PyInstaller is already installed")
    except ImportError:
        print("PyInstaller not found")
        if not install_pyinstaller():
            print("Setup failed. Please install PyInstaller manually:")
            print("pip install pyinstaller")
            return
    
    # Create executable
    if create_executable():
        print("\nSetup completed successfully!")
        print("\nTo use the application:")
        print("1. Run 'EyeRestReminder.exe' from the dist folder")
        print("2. Or use the batch file 'run_eye_rest_reminder.bat'")
        print("3. Enable 'Start with Windows' in the application settings")
    else:
        print("\nSetup failed. You can still run the Python script directly:")
        print("python eye_rest_reminder.py")

if __name__ == "__main__":
    main()
