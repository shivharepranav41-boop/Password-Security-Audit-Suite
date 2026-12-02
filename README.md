# Password Security Audit Suite

A beginner-friendly defensive cybersecurity project built with Python and Flask.

## Features
1. Password strength analyzer: complexity checks, estimated entropy and recommendations.
2. Hashing demonstration: SHA-256, SHA-512 and legacy MD5 fingerprints for synthetic demo text.
3. Password policy test cases: defensive scenarios and expected policy outcomes.
4. Theoretical risk estimator: illustrative search-space size from estimated entropy; it does not perform guessing.
5. JSON audit report: downloadable assessment and mitigation recommendations.

## Safety and scope
Use fictional sample data only. The application does not extract Linux shadow or Windows SAM credentials, access credential stores, generate attack wordlists, crack hashes, brute-force passwords or attempt logins. The hash demonstration is not a password-cracking tool. It only computes hashes for text manually entered into the local demo.

## Requirements
- Python 3.10+
- Flask

## Run on Windows
1. Extract the ZIP.
2. Open the project folder in VS Code.
3. Open Terminal > New Terminal.
4. Create a virtual environment:
   `python -m venv .venv`
5. Activate it:
   PowerShell: `.venv\\Scripts\\Activate.ps1`
   If PowerShell blocks activation, use Command Prompt:
   `.venv\\Scripts\\activate.bat`
6. Install packages:
   `pip install -r requirements.txt`
7. Start:
   `python app.py`
8. Open `http://127.0.0.1:5000` in your browser.

## Suggested demonstration
- Analyze a fictional short sample and then a longer passphrase.
- Enter `training-demo-123` in the hash lab.
- Load the policy test cases.
- Estimate theoretical risk for the sample.
- Download the JSON report.

## Project structure
```
Password_Security_Audit_Suite/
  app.py
  requirements.txt
  README.md
  PROJECT_REPORT.md
  templates/
    index.html
  static/
    app.js
    style.css
```
