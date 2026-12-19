# Task 3: Secure Coding Review

A practical Python security review comparing vulnerable code with a remediated implementation.

## Findings

| Issue | Vulnerable Pattern | Remediation |
| --- | --- | --- |
| Hardcoded credential | Password stored in source code | Read `ADMIN_PASSWORD` from the environment |
| SQL injection | Username inserted directly into SQL | Use a parameterized query |
| Command injection | Untrusted input appended to a shell command | Use an argument list and `shell=False` |

## Files

- `vulnerable_app.py` - intentionally insecure demonstration
- `secure_app.py` - remediated implementation
- `Security_Audit_Report.md` - detailed findings and recommendations
- `bandit_scan_results.txt` - output from a Bandit security scan

## Run

```bash
export ADMIN_PASSWORD="your-local-test-value"
python3 secure_app.py
```

Run the static analysis if Bandit is installed:

```bash
python3 -m pip install bandit
bandit -r .
```

## Scope

The vulnerable application is intentionally insecure and should not be used in production or exposed to untrusted input.
