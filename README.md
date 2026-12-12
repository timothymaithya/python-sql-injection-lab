# Python SQL Injection Lab - Full Runnable Version

## What this project does
Two complete Python programs that create a real SQLite database,
test normal login, wrong login, and SQL Injection exploit.
Run them and compare results.

## Files
- vulnerable.py - Vulnerable version using f-string
- patched.py - Fixed version using parameterized queries

## Vulnerability
CWE-89: SQL Injection
vulnerable.py builds query with f-string:
query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"

## Exploit
Username: admin' OR '1'='1
Password: anything

Query becomes:
SELECT * FROM users WHERE username='admin' OR '1'='1' AND password='anything'
'1'='1' is always true, so login is bypassed.

## Patch
patched.py uses:
cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
Input is treated as data, not code.

## Expected Output

vulnerable.py:
Normal login: True
Wrong login: False
EXPLOIT login: True  <- BUG, attacker is in!

patched.py:
Normal login: True
Wrong login: False
EXPLOIT login (should be False): False <- FIXED

## Why this fix works
Parameterization separates code from data. Blocking quotes is a wrong fix -
attacker can bypass with other payloads.
## How to run
python vulnerable.py
python patched.py

## How to run
python vulnerable.py
python patched.py
