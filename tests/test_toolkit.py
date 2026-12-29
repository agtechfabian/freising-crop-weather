"""Tests for the command-line part of the toolkit (src/toolkit.py)."""

import argparse

import pytest

from toolkit import station_id


def test_short_id_gets_leading_zeros():
    assert station_id("5404") == "05404"


def test_five_digit_id_stays_the_same():
    assert station_id("03668") == "03668"


def test_letters_are_refused():
    with pytest.raises(argparse.ArgumentTypeError):
        station_id("abc")


def test_six_digits_are_refused():
    with pytest.raises(argparse.ArgumentTypeError):
        station_id("123456")