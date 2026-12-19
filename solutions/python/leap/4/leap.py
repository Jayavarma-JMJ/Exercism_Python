"""Module for Leap Year"""

def leap_year(year):
    """Returns Bool if leap year"""
    if year % 4 == 0 and year % 100 != 0:
        return True
    if year % 400 == 0:
        return True
    return False
