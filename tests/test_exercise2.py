import os
import sqlite3
import subprocess

import pytest

import exercise2
from exercise2 import *


# bug report 1
def test_r1_is_passing_grade_5():
    assert is_passing(5) == True


# bug report 2
def test_r2_is_valid_password_empty_password():
    assert is_valid_password("") == False


# bug report 3
def test_r3_clamp_within_range():
    assert clamp(3, 1, 5) == 3
    assert clamp(0, 1, 5) == 1
    assert clamp(10, 1, 5) == 5
    assert clamp(7, 2, 8) == 7
    assert clamp(-1, 0, 10) == 0
    assert clamp(15, 10, 20) == 20
