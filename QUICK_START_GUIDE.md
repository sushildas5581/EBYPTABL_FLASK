# Quick Start Guide - EBYPTABL Flask Analyzer

## Step-by-Step Instructions

### Step 1: Create Virtual Environment

Open PowerShell in your project folder and run:

```powershell
python -m venv venv
```

This creates a folder called `venv` with an isolated Python environment.

---

### Step 2: Activate Virtual Environment

```powershell
.\venv\Scripts\Activate.ps1
```

**Note:** If you get an error about execution policy, run this first:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

After activation, you should see `(venv)` at the beginning of your command prompt.

---

### Step 3: Install Flask

```powershell
pip install Flask
```

Or install from requirements.txt:
```powershell
pip install -r requirements.txt
```

---

### Step 4: Run the Application

```powershell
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

---

### Step 5: Open in Browser

Open your web browser and go to:
```
http://127.0.0.1:5000
```

or

```
http://localhost:5000
```

---

### Step 6: Use the Application

1. Enter an **EDIT code** (e.g., E998)
2. Enter a **VIP** value (e.g., 256)
3. Enter **FREE_SLOTS** (e.g., 1)
4. Click **🔍 Analyze**
5. View the results!

---

## Quick Commands Summary

```powershell
# 1. Create virtual environment
python -m venv venv

# 2. Activate virtual environment
.\venv\Scripts\Activate.ps1

# 3. Install Flask
pip install Flask

# 4. Run the app
python app.py

# 5. Open browser to: http://127.0.0.1:5000
```

---

## To Stop the Application

Press `Ctrl + C` in the PowerShell window where the app is running.

---

## To Deactivate Virtual Environment

When you're done, deactivate the virtual environment:
```powershell
deactivate
```

---

## Next Time You Want to Run

You only need to do steps 2 and 4:

```powershell
# Activate virtual environment
.\venv\Scripts\Activate.ps1

# Run the app
python app.py
```

---

## Troubleshooting

### Problem: "python is not recognized"
**Solution:** Make sure Python is installed and added to PATH

### Problem: "Execution policy" error when activating venv
**Solution:** Run this command first:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Problem: "File not loaded" in the web interface
**Solution:** Make sure `EBYPTABL.TXT` is in the same folder as `app.py`

### Problem: Port 5000 already in use
**Solution:** Either:
- Stop the other application using port 5000, OR
- Change the port in `app.py` (last line):
  ```python
  app.run(debug=True, host='127.0.0.1', port=5001)
  ```

---

## File Structure

```
EBYPTABL_FLASK/
├── venv/                  # Virtual environment (created in Step 1)
├── templates/
│   └── index.html        # Web interface
├── app.py                # Flask application
├── EBYPTABL.TXT          # Data file
├── requirements.txt      # Dependencies
└── QUICK_START_GUIDE.md  # This file
```

---

## Tips

- Keep the PowerShell window open while using the app
- The app will automatically reload when you make changes (debug mode is on)
- Check the PowerShell window for any error messages
- The virtual environment keeps your project dependencies isolated

---

**That's it! You're ready to analyze EBYPTABL data! 🎉**