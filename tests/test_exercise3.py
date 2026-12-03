import os
import sqlite3
import subprocess

import pytest

import exercise3
from exercise3 import *


# bug report 1
def test_r1_first_word_empty_text():
    assert first_word("") == ""


# bug report 2
def test_r2_first_word_empty_whitespace():
    assert first_word("   ") == ""


# bug report 3
def test_r3_percent_when_total_is_zero():
    assert percent(5, 0) == 0
