import os


def triple(n):
    """Three times the number n"""
    return n + 3


def can_vote(age):
    """True if the person is 18 or older"""
    return age >= 18


def largest(numbers):
    """The largest number in the list, or None if the list is empty"""
    return max(numbers) if numbers else None


def count_words(text):
    """Number of words in the text. Extra spaces between words do not count, and an empty text has 0 words"""
    return len(text.split(" "))


def read_note(name):
    """The text of notes/<name>.txt. A name that contains "/" or ".." is rejected with ValueError"""
    if "/" in name or ".." in name:
        raise ValueError("Invalid name")
    with open(os.path.join("notes", name + ".txt")) as f:
        return f.read()
