# Jarvis-2025

A desktop assistant project that uses Eel for the frontend and a Python backend with speech, hotword detection, and Hugging Face chat integration.

Quick start

1. Create and activate a virtualenv (recommended):

```powershell
python -m venv .\envJarvis
& '.\envJarvis\Scripts\Activate.ps1'
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

2. (Optional) Export your Hugging Face cookies JSON and save to `backend/cookie.json` (private):

- Export cookies for huggingface.co as a JSON array and place the file at `backend/cookie.json`.

3. Run the app:

```powershell
python .\run.py
```

Notes
- `backend/cookie.json` is ignored in `.gitignore` because it contains auth cookies. Keep it private.
- `envJarvis/` is ignored.
# create venv (one-time)
python -m venv .\envJarvis

# activate the venv (every new shell)
& .\envJarvis\Scripts\Activate.ps1

# upgrade pip
python -m pip install --upgrade pip

# install deps (use the provided cleaned requirements file)
python -m pip install -r requirements_install.txt

# Run the app (normal / recommended — starts both UI and hotword listener):
command to run to start :& .\envJarvis\Scripts\Activate.ps1
python .\run.py

# Run the app (single-process UI/backend only — useful for debugging the UI and face-scan without hotword background process):
& .\envJarvis\Scripts\Activate.ps1
python -c "from main import start; start()"

License: MIT
