# Bug reports for exercise4.py

Line: 8
Problem: check_admin returns True for any password that is not the admin password, but the docstring says it should return True only if the password is the admin password.
Example: check_admin("wrong") returns True, expected False.
Fix: return password == ADMIN_PASSWORD

Line: 14
Problem: find_user is vulnerable to SQL injection because it directly interpolates user input into a SQL query without escaping.
Example: find_user(db, "'; DROP TABLE users; --") executes malicious SQL, potentially deleting the users table.
Fix: return db.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
