# EBYPTABL Flask Analyzer - Setup Guide

## Overview
This is a simple Flask web application that analyzes the EBYPTABL.TXT file to find available sequence slots for inserting new entries.

## Requirements
- Python 3.7 or higher
- Flask 3.0.0

## Installation Steps

### 1. Install Flask
Open your terminal/command prompt and run:
```bash
pip install Flask
```

Or install from requirements.txt:
```bash
pip install -r requirements.txt
```

### 2. Verify Files
Make sure you have these files in your directory:
- `app.py` - Main Flask application
- `EBYPTABL.TXT` - Data file to analyze
- `templates/index.html` - Web interface template

### 3. Run the Application
```bash
python app.py
```

### 4. Access the Application
Open your web browser and go to:
```
http://127.0.0.1:5000
```

## How to Use

1. **Enter EDIT Code**: Type the edit code you want to search for (e.g., E998, E417, F956)
2. **Enter VIP**: Type the VIP value (e.g., 256, 413, 858, 999)
3. **Enter FREE_SLOTS**: Enter how many consecutive slots you need (default is 1)
4. **Click Analyze**: The application will show you:
   - ✓ **Gap Found**: Shows where you can insert new entries
   - ⚠ **No Gap Found**: Recommends coding after the last entry
   - ✗ **EDIT Not Found**: The EDIT/VIP combination doesn't exist

## Example Queries

Try these examples by clicking on them in the web interface:
- EDIT: E998, VIP: 256, FREE_SLOTS: 1
- EDIT: E998, VIP: 413, FREE_SLOTS: 1
- EDIT: E417, VIP: 999, FREE_SLOTS: 3
- EDIT: F956, VIP: 256, FREE_SLOTS: 5

## Stopping the Application

Press `Ctrl+C` in the terminal where the app is running.

## Troubleshooting

**Problem**: "File not loaded" error
**Solution**: Make sure `EBYPTABL.TXT` is in the same directory as `app.py`

**Problem**: "Port already in use" error
**Solution**: Either stop the other application using port 5000, or change the port in `app.py`:
```python
app.run(debug=True, host='127.0.0.1', port=5001)  # Change 5000 to 5001
```

**Problem**: Flask not found
**Solution**: Install Flask using: `pip install Flask`

## Key Differences from Gradio Version

1. **Simpler Setup**: Only requires Flask (no Gradio dependency)
2. **Standard Web Interface**: Uses HTML/CSS/JavaScript
3. **Same Functionality**: All analysis features work the same way
4. **Easier to Customize**: Standard web technologies make it easy to modify

## File Structure
```
EBYPTABL_FLASK/
├── app.py                 # Main Flask application
├── EBYPTABL.TXT          # Data file
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html        # Web interface
└── FLASK_SETUP.md        # This file
```

## Notes

- The application filters data to only show rows where SUB_PLN=780 and SVC_PLN=780
- All analysis is done server-side in Python
- The web interface is responsive and works on mobile devices
- Debug mode is enabled by default (turn off for production)