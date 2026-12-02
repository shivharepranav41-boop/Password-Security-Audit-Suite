# Project Report: Password Security Audit Suite

## 1. Introduction
Passwords are a common authentication mechanism. Weak, reused or predictable passwords can increase the risk of unauthorised access. This project provides a local defensive learning environment for assessing password quality and understanding secure password handling.

## 2. Objectives
- Assess sample password complexity and estimated entropy.
- Demonstrate cryptographic hash outputs using synthetic text.
- Present defensive password-policy test scenarios.
- Explain theoretical search-space risk without performing password guessing.
- Generate a structured security audit report with mitigation advice.

## 3. Tools and Technologies
- Programming language: Python
- Web framework: Flask
- Frontend: HTML, CSS and JavaScript
- Python modules: hashlib, math, re, json, datetime, io

## 4. System Modules
### Module 1: Password Strength Analyzer
Checks length and character categories, estimates entropy and provides improvement recommendations. The estimate is educational and should not be treated as a formal password-strength guarantee.

### Module 2: Hashing Demonstration
Calculates SHA-256, SHA-512 and MD5 fingerprints for user-entered synthetic demo text. MD5 is included only to demonstrate a legacy hash and is not recommended for password storage. Production password storage should use a dedicated password-hashing scheme such as Argon2id, scrypt or bcrypt.

### Module 3: Password Policy Test Cases
Provides defensive scenarios such as minimum length, character variety, repeated patterns, compromised-password screening and password reuse. It describes expected policy behaviour without creating a password-guessing wordlist.

### Module 4: Theoretical Risk Estimator
Uses the entropy estimate to illustrate a theoretical search-space size. It does not generate candidates, attempt guesses or connect to accounts.

### Module 5: Audit Report
Exports the assessment, test cases and mitigation recommendations to JSON.

## 5. Workflow
1. Start the local Flask application.
2. Enter fictional sample text in the analyzer.
3. Review the complexity checks and recommendations.
4. Use synthetic text in the hashing demonstration.
5. Load defensive policy test scenarios.
6. Review the theoretical risk estimate.
7. Download the JSON audit report.

## 6. Security and Ethical Scope
The application is designed for defensive education and local use. It does not extract credentials from Linux shadow files or Windows SAM, access operating-system credential stores, crack hashes, perform brute-force attacks, or attempt authentication against any system. Only fictional sample data should be entered.

## 7. Mitigation Recommendations
- Use unique passwords for each service.
- Prefer long passphrases.
- Use a reputable password manager.
- Enable multi-factor authentication.
- Store passwords using Argon2id, scrypt or bcrypt with appropriate parameters.
- Apply login rate limits and monitor suspicious authentication activity.
- Never store or transmit plaintext passwords unnecessarily.

## 8. Conclusion
The Password Security Audit Suite demonstrates practical defensive password assessment concepts using a simple Python web application. It provides password-quality feedback, a synthetic hashing demonstration, policy test scenarios, a theoretical risk explanation and a downloadable audit report.
