from flask import Flask, render_template, request, jsonify, send_file
from datetime import datetime, timezone
import hashlib, math, io, json, re

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 1 * 1024 * 1024

def analyze_password(password):
    if not password:
        return {"score": 0, "label": "Not analysed", "entropy": 0, "checks": [], "suggestions": ["Enter a sample password to begin."]}
    checks = [
        ("At least 12 characters", len(password) >= 12),
        ("Contains lowercase letters", bool(re.search(r"[a-z]", password))),
        ("Contains uppercase letters", bool(re.search(r"[A-Z]", password))),
        ("Contains numbers", bool(re.search(r"\d", password))),
        ("Contains symbols", bool(re.search(r"[^A-Za-z0-9]", password))),
        ("Does not contain spaces at the ends", password == password.strip()),
    ]
    pool = 0
    if re.search(r"[a-z]", password): pool += 26
    if re.search(r"[A-Z]", password): pool += 26
    if re.search(r"\d", password): pool += 10
    if re.search(r"[^A-Za-z0-9]", password): pool += 32
    entropy = round(len(password) * math.log2(pool), 1) if pool > 1 else 0
    score = sum(ok for _, ok in checks)
    if len(password) < 8 or entropy < 28: label = "Weak"
    elif score <= 3 or entropy < 50: label = "Moderate"
    elif score <= 5 or entropy < 75: label = "Strong"
    else: label = "Very strong"
    suggestions = []
    if len(password) < 12: suggestions.append("Use at least 12 characters; a longer passphrase is easier to remember.")
    if not re.search(r"[A-Z]", password): suggestions.append("Add uppercase characters if required by your organisation's policy.")
    if not re.search(r"[a-z]", password): suggestions.append("Include lowercase characters.")
    if not re.search(r"\d", password): suggestions.append("Include numbers where the policy requires them.")
    if not re.search(r"[^A-Za-z0-9]", password): suggestions.append("Include a symbol where appropriate.")
    if re.search(r"(.)\1{2,}", password): suggestions.append("Avoid long repeated-character sequences.")
    if re.search(r"1234|abcd|qwerty|password", password.lower()): suggestions.append("Avoid common sequences and predictable words.")
    if not suggestions: suggestions.append("Good result. Keep this password unique and enable multi-factor authentication.")
    return {"score": score, "label": label, "entropy": entropy, "checks": checks, "suggestions": suggestions}

def policy_test_cases():
    return [
        {"test": "Minimum length", "scenario": "A sample is shorter than the organisation's minimum length.", "expected": "Reject or request a longer passphrase."},
        {"test": "Character variety", "scenario": "A sample uses only one character category.", "expected": "Apply the organisation's password policy."},
        {"test": "Repeated pattern", "scenario": "A sample contains repeated characters or a simple sequence.", "expected": "Flag predictable patterns."},
        {"test": "Known compromised password", "scenario": "A sample matches a password on an approved, privacy-safe denylist.", "expected": "Block it without revealing the original value."},
        {"test": "Password reuse", "scenario": "A user attempts to reuse a password from another service.", "expected": "Encourage unique passwords and MFA."}
    ]

def risk_estimate(password):
    result = analyze_password(password)
    entropy = result["entropy"]
    space = int(2 ** min(entropy, 1023)) if entropy else 0
    # Illustrative theoretical metric only; no candidate generation or guessing is performed.
    return {"entropy": entropy, "search_space": str(space), "note": "Illustrative estimate only. This application does not perform password guessing, cracking, or login attempts."}

@app.route("/")
def home():
    return render_template("index.html")

@app.post("/api/analyze")
def api_analyze():
    data = request.get_json(silent=True) or {}
    return jsonify(analyze_password(str(data.get("password", ""))[:256]))

@app.get("/api/policy-tests")
def api_policy_tests():
    return jsonify(policy_test_cases())

@app.post("/api/hash-demo")
def api_hash_demo():
    data = request.get_json(silent=True) or {}
    sample = str(data.get("sample", ""))[:500]
    if not sample:
        return jsonify({"error": "Enter non-sensitive demo text."}), 400
    raw = sample.encode("utf-8")
    return jsonify({
        "sha256": hashlib.sha256(raw).hexdigest(),
        "sha512": hashlib.sha512(raw).hexdigest(),
        "md5": hashlib.md5(raw).hexdigest(),
        "warning": "Use only synthetic demo text. MD5 is shown for education and is not recommended for password storage. Real password storage should use a dedicated password-hashing function such as Argon2id, scrypt, or bcrypt."
    })

@app.post("/api/risk")
def api_risk():
    data = request.get_json(silent=True) or {}
    password = str(data.get("password", ""))[:256]
    if not password:
        return jsonify({"error": "Enter a sample password."}), 400
    return jsonify(risk_estimate(password))

@app.post("/api/report")
def api_report():
    data = request.get_json(silent=True) or {}
    password = str(data.get("password", ""))[:256]
    analysis = analyze_password(password)
    report = {
        "project": "Password Security Audit Suite",
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "assessment": analysis,
        "policy_test_cases": policy_test_cases(),
        "recommendations": [
            "Use unique passwords for every service.",
            "Prefer long passphrases and a reputable password manager.",
            "Enable multi-factor authentication.",
            "Use Argon2id, scrypt, or bcrypt for password storage.",
            "Apply login rate limits, monitoring, and account lockout safeguards carefully.",
            "Never store plaintext passwords or share credential files."
        ],
        "scope": "Defensive assessment using user-entered sample text only. No real credential extraction, cracking, or login attempts."
    }
    payload = json.dumps(report, indent=2).encode("utf-8")
    return send_file(io.BytesIO(payload), mimetype="application/json", as_attachment=True,
                     download_name="password_security_audit_report.json")

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
