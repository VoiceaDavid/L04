import os
import sqlite3
import subprocess

import pytest

import homework
from homework import *


# bug report 1
def test_r1_can_vote_at_18():
    assert can_vote(18) == True


# bug report 2
def test_r2_largest_empty_list():
    assert largest([]) == None


# bug report 3
def test_r3_count_words_multiple_spaces():
    assert count_words("a  b  c") == 3


def test_r3_count_words_empty_text():
    assert count_words("") == 0


# bug report 4
def test_r4_read_note_path_traversal():
    with pytest.raises(ValueError, match="Invalid name"):
        read_note("../secret.txt")
