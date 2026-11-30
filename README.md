# Secure Password Management System

A local-first password vault demo featuring a master account, authenticator-app two-factor verification, AES-256-GCM encryption for saved secrets, and SQLite/SQLAlchemy persistence.

## Features
- Registration and password-hash-based login
- TOTP two-factor authentication using an authenticator app
- Encrypted saved credentials using AES-GCM
- Per-user vault entries and delete action
- SQLAlchemy database models; SQLite by default

## Tech stack
Python, Flask, SQLAlchemy, SQLite (optional SQL Server), AES-GCM, PyOTP/TOTP, HTML/CSS.

## Run locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```
Set secrets before running. PowerShell:
```powershell
$env:SECRET_KEY="replace-this-with-a-long-random-secret"
$env:VAULT_KEY="replace-this-with-a-different-long-random-secret"
python app.py
```
macOS/Linux:
```bash
export SECRET_KEY="replace-this-with-a-long-random-secret"
export VAULT_KEY="replace-this-with-a-different-long-random-secret"
python app.py
```
Open http://127.0.0.1:5000. Create an account, add the displayed TOTP secret to an authenticator app, activate 2FA, and then save test credentials.

## Tests
```bash
pytest
```

## Important security limitations
This is an educational portfolio project, not a production password manager. The TOTP secret is shown as text during enrollment rather than a QR code. The vault encryption key is supplied by the server environment, not derived from the user's master password; the server can decrypt vault entries. Do not store real passwords in this demo. A production system needs a reviewed key-derivation design, secure key storage, CSRF protection, HTTPS, rate limiting, backup/recovery, audit logging, and independent security review.
