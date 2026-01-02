# First, create a templatetags directory in your pharmacy_site app if it doesn't exist already
# pharmacy_site/templatetags/__init__.py
# This file can be empty, it just indicates that the directory is a Python package

# pharmacy_site/templatetags/custom_filters.py
from django import template

register = template.Library()

@register.filter(name='multiply')
def multiply(value, arg):
    """Multiplies the value by the argument"""
    try:
        return float(value) * float(arg)
    except (ValueError, TypeError):
        return ''