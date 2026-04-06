# EBYPTABL Sequence Analyzer

A Flask web application that analyzes the Error Bypass Table (EBYPTABL.TXT) to find available sequence slots for inserting new entries.

## 🎯 Purpose

This tool helps you identify gaps in the EBYPTABL sequence numbers where new entries can be inserted. It filters data by SUB_PLN=780 and SVC_PLN=780, then searches for available slots based on EDIT code, VIP value, and the number of consecutive slots needed.

## 📋 Requirements

- Python 3.7 or higher
- Flask 3.0.0

## 🚀 Quick Start

### Step 1: Create Virtual Environment (Recommended)

Open PowerShell/Terminal in your project folder:

```powershell
python -m venv venv
```

**Note for Windows PowerShell:** If you get an execution policy error, run this first:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Step 2: Activate Virtual Environment

**Windows PowerShell:**
```powershell
.\venv\Scripts\Activate.ps1
```

**Windows CMD:**
```cmd
venv\Scripts\activate.bat
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

After activation, you should see `(venv)` at the beginning of your command prompt.

### Step 3: Install Flask

```bash
pip install Flask
```

Or install from requirements.txt:
```bash
pip install -r requirements.txt
```

### Step 4: Verify Files

Ensure these files are in your directory:
- `app.py` - Main Flask application
- `EBYPTABL.TXT` - Data file to analyze
- `templates/index.html` - Web interface template
- `requirements.txt` - Python dependencies

### Step 5: Run the Application

```bash
python app.py
```

You should see output like:
```
📂 Reading file: EBYPTABL.TXT
📄 Total lines in file: XXXX
✅ Parsing complete!
   Total rows parsed: XXXX
   Rows matching SUB_PLN=780 & SVC_PLN=780: XXXX
 * Running on http://127.0.0.1:5000
```

### Step 6: Access the Application

Open your web browser and navigate to:
```
http://127.0.0.1:5000
```
or
```
http://localhost:5000
```

### To Stop the Application

Press `Ctrl+C` in the terminal where the app is running.

### To Deactivate Virtual Environment

When you're done:
```bash
deactivate
```

### Next Time You Run

You only need to activate the virtual environment and run the app:

```bash
# Activate virtual environment
.\venv\Scripts\Activate.ps1  # Windows PowerShell
# or: source venv/bin/activate  # Linux/Mac

# Run the app
python app.py
```

## 📂 File Structure

```
EBYPTABL_FLASK/
├── venv/                  # Virtual environment (after setup)
├── templates/
│   └── index.html        # Web interface with responsive design
├── app.py                # Main Flask application with analyzer logic
├── EBYPTABL.TXT          # Data file (fixed-width format)
├── requirements.txt      # Python dependencies (Flask==3.0.0)
├── README.md             # This file
└── *.md                  # Additional documentation files
```

## 🎯 How to Use

1. **Enter EDIT Code** (Required): Type the edit code to search for (e.g., E417, F956, E998)
2. **Enter VIP** (Required): Specify the VIP value to filter by (e.g., 256, 413, 858, 999)
3. **Enter FREE_SLOTS** (Required): Number of consecutive sequence slots needed (default: 1)
4. **Click Analyze**: The application will search and provide recommendations

## 📊 Output Scenarios

### ✓ Gap Found (Success)
Shows two boundary rows where you can insert new entries:
- Row before the gap (with all 6 fields: SUB_PLN, SVC_PLN, NETWORK_ID, VIP, SEQ, EDIT)
- Row after the gap (with all 6 fields)
- Available slot range (e.g., "0003 through 0099")
- Total number of available slots

### ⚠ No Gap Found (Warning)
- Shows the last row for that EDIT code and VIP combination
- Recommends coding after the last sequence number
- Indicates no sufficient gap exists between existing entries

### ✗ EDIT Not Found (Error)
- Indicates the EDIT/VIP combination doesn't exist in the filtered data
- Recommends starting with SEQ 0001
- Shows first 20 available EDIT codes for reference

## 💡 Example Queries

Try these examples (click them in the web interface):

**Example 1: Finding gap for E998 with VIP 256**
```
Input:
- EDIT: E998
- VIP: 256
- FREE_SLOTS: 1

Output:
✓ Sufficient Gap Found
Gap of X slots found between SEQ XXXX and YYYY
Available slots: XXXX through YYYY
```

**Example 2: No gap scenario**
```
Input:
- EDIT: E417
- VIP: 999
- FREE_SLOTS: 3

Output:
⚠ No Sufficient Gap Found
Recommendation: Code after SEQ XXXX
```

**Example 3: EDIT not found**
```
Input:
- EDIT: Z999
- VIP: 256
- FREE_SLOTS: 5

Output:
✗ EDIT Not Found
INPUT Z999 not present in the table (with VIP=256)
Recommendation: Start with SEQ 0001
```

## 🔍 How It Works

### 1. File Parsing
Parses EBYPTABL.TXT using fixed-width column positions:
- **SUB PLN**: positions 0-2 (3 characters)
- **SVC PLN**: positions 4-6 (3 characters)
- **NETWORK ID**: positions 8-14 (7 characters)
- **VIP**: positions 16-19 (4 characters)
- **SEQ**: positions 21-24 (4 characters)
- **EDIT**: positions 26-30 (5 characters)

### 2. Data Filtering
- Skips first 4 header lines
- Filters to only include rows where SUB_PLN=780 AND SVC_PLN=780
- Validates and parses each row

### 3. Gap Analysis
- Finds all rows matching the input EDIT code and VIP
- Sorts by SEQ value
- Calculates gaps between consecutive SEQ values: `gap = next_seq - current_seq - 1`
- Identifies gaps that meet or exceed the FREE_SLOTS requirement

### 4. Recommendations
- If gap found: Shows boundary rows and available slot range
- If no gap: Recommends coding after the last sequence
- If EDIT not found: Suggests starting with SEQ 0001

## 🛠️ Troubleshooting

### Python Not Recognized
**Problem**: "python is not recognized" error
**Solution**: Make sure Python is installed and added to PATH

### Execution Policy Error (Windows)
**Problem**: Cannot activate virtual environment due to execution policy
**Solution**: Run this command first:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### File Not Found Error
**Problem**: "File not loaded" error displayed
**Solution**: Ensure `EBYPTABL.TXT` is in the same directory as `app.py`

### Port Already in Use
**Problem**: "Port already in use" error when starting
**Solution**: Either stop the other application using port 5000, or change the port in `app.py`:
```python
app.run(debug=True, host='127.0.0.1', port=5001)  # Change to 5001 or another port
```

### Flask Not Installed
**Problem**: "ModuleNotFoundError: No module named 'flask'"
**Solution**: Make sure virtual environment is activated, then install Flask:
```bash
pip install Flask
```

### Invalid Input
**Problem**: Error messages about invalid inputs
**Solution**: Ensure all required fields are filled:
- EDIT code must not be empty
- VIP must not be empty
- FREE_SLOTS must be a positive integer (≥1)

## 🎨 Features

- ✅ Clean, responsive web interface
- ✅ Real-time analysis with loading indicator
- ✅ Color-coded results (green/orange/red)
- ✅ Example inputs for quick testing
- ✅ Detailed output with all 6 data fields
- ✅ Input validation and error handling
- ✅ VIP-based filtering for accurate results
- ✅ Mobile-friendly design

## 🔧 Technical Details

- **Framework**: Flask 3.0.0
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Data Format**: Fixed-width text file
- **Encoding**: UTF-8 with error handling
- **Server**: Development server (127.0.0.1:5000)
- **Debug Mode**: Enabled by default (disable for production)

## 📝 Notes

- The application runs locally and is not accessible from other computers by default
- Debug mode is enabled for development (shows detailed error messages and auto-reloads)
- All analysis is performed server-side in Python
- The web interface automatically updates without page refresh
- Virtual environment keeps your project dependencies isolated
- Keep the terminal window open while using the app
- Check the terminal for any error messages

## 🔒 Production Deployment

For production use, consider:
1. Disable debug mode: `app.run(debug=False)`
2. Use a production WSGI server (e.g., Gunicorn, uWSGI)
3. Add proper error logging
4. Implement authentication if needed
5. Use environment variables for configuration
6. Set up proper firewall rules
7. Use HTTPS with SSL certificates

## 💡 Tips

- Use virtual environment to avoid dependency conflicts
- The app automatically reloads when you make changes (debug mode)
- Try the example queries first to understand the output format
- Check the terminal output for parsing statistics
- All data is filtered to SUB_PLN=780 and SVC_PLN=780 automatically

## 📄 License

This tool is provided as-is for analyzing EBYPTABL files.

---

**Made with Flask** 🐍