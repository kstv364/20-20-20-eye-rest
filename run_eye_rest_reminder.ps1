# 20-20-20 Eye Rest Reminder PowerShell Launcher
# This script starts the Python application with proper error handling

Write-Host "Starting 20-20-20 Eye Rest Reminder..." -ForegroundColor Green

# Get the script directory
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Definition
Set-Location $ScriptDir

# Try to find Python executable
$PythonExe = $null

# First try the virtual environment
$VenvPython = Join-Path $ScriptDir ".venv\Scripts\python.exe"
if (Test-Path $VenvPython) {
    $PythonExe = $VenvPython
    Write-Host "Using virtual environment Python: $VenvPython" -ForegroundColor Yellow
}
# Try system Python commands
elseif (Get-Command python -ErrorAction SilentlyContinue) {
    $PythonExe = "python"
    Write-Host "Using system Python: python" -ForegroundColor Yellow
}
elseif (Get-Command py -ErrorAction SilentlyContinue) {
    $PythonExe = "py"
    Write-Host "Using Python launcher: py" -ForegroundColor Yellow
}
elseif (Get-Command python3 -ErrorAction SilentlyContinue) {
    $PythonExe = "python3"
    Write-Host "Using Python 3: python3" -ForegroundColor Yellow
}
else {
    Write-Host "Error: Python is not installed or not in PATH" -ForegroundColor Red
    Write-Host "Please install Python from https://python.org" -ForegroundColor Yellow
    Write-Host "Make sure to check 'Add Python to PATH' during installation" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

# Run the application
try {
    Write-Host "Launching application..." -ForegroundColor Green
    & $PythonExe "eye_rest_reminder.py"
}
catch {
    Write-Host "Error running application: $_" -ForegroundColor Red
    Write-Host "You can try running manually with: $PythonExe eye_rest_reminder.py" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
}
