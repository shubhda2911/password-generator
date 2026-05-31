# utils.py
"""Utility functions for the password generator"""
import re
from datetime import datetime
from config import DEFAULT_VALUES, EXPORT_FILENAME_PREFIX, EXPORT_FILENAME_EXTENSION, EXPORT_DATETIME_FORMAT

def sanitize_input(text):
    """Remove extra whitespace and sanitize input"""
    if not text:
        return ""
    return ' '.join(text.strip().split())

def extract_numbers(text):
    """Extract only digits from a string"""
    if not text:
        return ""
    return ''.join(filter(str.isdigit, text))

def format_name(name):
    """Format name to title case"""
    if not name:
        return ""
    return name.strip().title()

def parse_dob(dob_string):
    """Parse date of birth and return components"""
    if not dob_string or '/' not in dob_string:
        return None
    
    try:
        parts = dob_string.split('/')
        if len(parts) == 3:
            day, month, year = parts
            return {
                'day': day.zfill(2),
                'month': month.zfill(2),
                'year': year,
                'year_short': year[-2:] if len(year) >= 2 else year
            }
    except:
        pass
    return None

def get_default_value(field_name):
    """Get default value for a field if empty"""
    return DEFAULT_VALUES.get(field_name, "")

def generate_export_filename():
    """Generate a filename for exporting passwords"""
    timestamp = datetime.now().strftime(EXPORT_DATETIME_FORMAT)
    return f"{EXPORT_FILENAME_PREFIX}_{timestamp}{EXPORT_FILENAME_EXTENSION}"

def truncate_string(text, max_length, from_start=False):
    """Truncate string to max_length"""
    if not text or len(text) <= max_length:
        return text
    
    if from_start:
        return '...' + text[-(max_length-3):]
    else:
        return text[:max_length-3] + '...'

def has_uppercase(text):
    """Check if string has uppercase letters"""
    return any(c.isupper() for c in text)

def has_lowercase(text):
    """Check if string has lowercase letters"""
    return any(c.islower() for c in text)

def has_digit(text):
    """Check if string has digits"""
    return any(c.isdigit() for c in text)

def has_special(text, special_chars):
    """Check if string has special characters"""
    return any(c in special_chars for c in text)

def count_unique_chars(text):
    """Count unique characters in string"""
    return len(set(text))