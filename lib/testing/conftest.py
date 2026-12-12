#!/usr/bin/env python3

"""Pytest hooks used to make test output easier to read."""


def pytest_itemcollected(item):
    """Show the test class and test docstrings as each test's display name."""
    par = item.parent.obj
    node = item.obj
    pref = par.__doc__.strip() if par.__doc__ else par.__class__.__name__
    suf = node.__doc__.strip() if node.__doc__ else node.__name__
    if pref or suf:
        item._nodeid = ' '.join((pref, suf))