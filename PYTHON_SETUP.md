# Python Installation and Setup Guide

## Problem
Python is not installed or not in your system PATH.

## Solution 1: Install Python from python.org (Recommended)

1. Download Python installer from: https://www.python.org/downloads/
2. Choose Python 3.11 or 3.10 (latest stable)
3. **IMPORTANT**: Check "Add Python to PATH" during installation
4. Complete the installation
5. Restart your terminal and try again

## Solution 2: Use Windows Package Manager (winget)

Run this in PowerShell (as Administrator):
```powershell
winget install Python.Python.3.11
```

Then restart your terminal.

## Solution 3: Disable Microsoft Store Python Alias

If you already have Python installed but the Microsoft Store shortcut is blocking it:

1. Open Settings > Apps > Advanced app settings
2. Find "python" and "python3" in app execution aliases
3. Toggle OFF to disable the Microsoft Store redirect
4. Restart your terminal

## After Installing Python

1. Verify installation:
   ```powershell
   python --version
   py --version
   ```

2. Install dependencies:
   ```powershell
   python -m pip install -r requirements.txt
   ```

3. Initialize database:
   ```powershell
   python create_db.py
   ```

4. Run the server:
   ```powershell
   python app.py
   ```

## Troubleshooting

If you still get errors after installation:

1. **Close all terminals** and VS Code
2. **Restart your computer** (to refresh environment variables)
3. Open a **fresh PowerShell terminal**
4. Navigate to the project folder
5. Try `python --version` again

If issues persist, you can use the Python launcher directly:
```powershell
py -3 -m pip install -r requirements.txt
py -3 create_db.py
py -3 app.py
```

## Need Help?

- Python Installation FAQ: https://docs.python.org/3/using/windows.html
- VS Code Python Setup: https://code.visualstudio.com/docs/languages/python
