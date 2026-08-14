# JWT Secret Generator

A small Python desktop app that automatically generates a secure JWT secret when opened and copies it to your clipboard — no button needed.

## What it does

- Generates a cryptographically secure JWT secret using Python's built-in `secrets` module.
- Formats it as `JWT_SECRET=<generated_secret>` and copies it to the clipboard immediately on startup.
- Shows a status message confirming the copy was successful.
- If the clipboard copy fails, displays the secret in a read-only text box so you can copy it manually.

## Requirements

- Python 3.7+
- `pyperclip`

## Install dependencies

```bash
pip install -r requirements.txt
```

## Run the app

```bash
python generate_jwt_secret_gui.py
```

## Compile to `.exe` (Windows)

Install PyInstaller:

```bash
pip install pyinstaller
```

Build the executable:

```bash
pyinstaller --onefile --noconsole generate_jwt_secret_gui.py
```

The `.exe` will be generated in the `dist/` folder:

```
dist/generate_jwt_secret_gui.exe
```

Double-click it to run — no Python installation required on the target machine.
