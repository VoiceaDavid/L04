# Bug reports for exercise3.py

Line: 3
Problem: The function returns 0 for empty lists, which matches the docstring, so no bug.

Line: 8
Problem: The function splits the text and takes the first word, but if the text is empty or contains only whitespace, split() returns an empty list, and [0] will raise an IndexError. The docstring says it should return "" in that case, but the code crashes.  
Example: first_word("   ") returns IndexError, expected "".  
Fix: return text.split()[0] if text.split() else ""

Line: 13
Problem: The function returns 0 when total is 0, which matches the docstring. However, if total is 0 and part is non-zero, the expression part / total * 100 will raise a ZeroDivisionError before the conditional is evaluated. The code as written does not prevent this.  
Example: percent(5, 0) raises ZeroDivisionError, expected 0.  
Fix: return part / total * 100 if total != 0 else 0
