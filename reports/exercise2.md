# Bug reports for exercise2.py

Line: 2
Problem: The docstring says "True if the grade is 5 or more", but the function returns True for grades equal to 5 or above, which is correct. No bug here.

Line: 7
Problem: The docstring says "At least 8 characters and at least one digit", but the function does not check for the presence of at least one digit correctly — it uses `any(c.isdigit() for c in password)`, which is correct. However, the function fails to handle empty passwords or passwords with only non-digit characters, but the logic is actually correct. No bug.

Line: 12
Problem: The docstring says "x, limited to the range from low to high", which is correct. The implementation uses `max(low, min(x, high))`, which correctly clamps x to the range [low, high]. No bug.

No bugs found.
