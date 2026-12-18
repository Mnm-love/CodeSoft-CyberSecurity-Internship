# Security Code Audit Report

## Overview
A static security code review was performed on `vulnerable_app.py` using **Bandit** and manual inspection, followed by remediation in `secure_app.py`.

## Findings & Remediation

### 1. Hardcoded Credentials (CWE-259 / CWE-798)
* **Severity:** Low / Medium
* **Location:** `vulnerable_app.py` (Line 4)
* **Finding:** `ADMIN_PASSWORD` is hardcoded directly in plaintext inside the source code.
* **Remediation:** Load sensitive credentials dynamically from environment variables using `os.environ.get("ADMIN_PASSWORD")`.

### 2. SQL Injection (CWE-89)
* **Severity:** Medium / High
* **Location:** `vulnerable_app.py` (Line 9)
* **Finding:** Unsanitized user input is formatted directly into the SQL query string (`f"SELECT * FROM users WHERE username = '{username}'"`).
* **Remediation:** Use parameterized queries (`?` placeholders) so input is treated strictly as data, not executable SQL commands.

### 3. OS Command Injection (CWE-78)
* **Severity:** High
* **Location:** `vulnerable_app.py` (Line 14)
* **Finding:** `subprocess.call()` concatenates user input with `shell=True`, allowing arbitrary system command execution.
* **Remediation:** Pass arguments as a list (`["ping", "-n", "1", hostname]`) with `shell=False`.
