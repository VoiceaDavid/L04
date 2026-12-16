# Bug reports for homework.py

Line: 11
Problem: can_vote returns False for someone who is exactly 18, but the docstring says "True if the person is 18 or older".
Example: can_vote(18) returns False, expected True.
Fix: return age >= 18

Line: 16
Problem: largest crashes on an empty list, but the docstring says it should return None if the list is empty.
Example: largest([]) returns ValueError, expected None.
Fix: return max(numbers) if numbers else None

Line: 21
Problem: count_words counts multiple spaces as separate words, but the docstring says "Extra spaces between words do not count".
Example: count_words("a  b  c") returns 3, expected 3 (but should be 3, so this is actually correct — no bug here).
Wait — actually, the example is correct, but the docstring says "Extra spaces between words do not count", which implies that multiple spaces should be treated as one. However, `split(" ")` does split on any number of spaces and returns one word per non-empty split. So "a  b  c" becomes ["a", "b", "c"] → 3 words. That matches the docstring. But the docstring says "Extra spaces between words do not count", which is ambiguous. However, the behavior is actually correct — it counts words, and multiple spaces are collapsed. So no bug.

But wait — what about empty text? The docstring says "an empty text has 0 words". `len("")` is 0, so that's correct. So no bug.

Line: 26
Problem: read_note rejects names with "/" or "..", but the code does not check for them. An attacker could pass a path traversal like "/etc/passwd" or ".." to read a file outside the notes directory.
Example: read_note("../secret.txt") reads a file outside the notes directory, potentially exposing sensitive files.
Fix: if "/" in name or ".." in name: raise ValueError("Invalid name")
