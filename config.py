# config.py
"""Configuration settings for the password generator"""

# Special characters available for password generation
SPECIAL_CHARS = ['@', '#', '$', '%', '&', '*', '!', '?', '+', '=', '-', '_', '~']

# Default values for empty inputs
DEFAULT_VALUES = {
    'username': 'user',
    'father_name': 'father',
    'mother_name': 'mother',
    'friend_name': 'friend',
    'pet_name': 'pet',
    'contact': '1234',
    'dob': '01/01/2000'
}

# Password requirements
MIN_PASSWORD_LENGTH = 12
MAX_PASSWORD_LENGTH = 32
DEFAULT_PASSWORD_LENGTH = 14
DEFAULT_PASSWORD_COUNT = 5

# Strength score thresholds
STRONG_THRESHOLD = 7
MEDIUM_THRESHOLD = 5

# GUI settings
WINDOW_TITLE = "🔐 Secure Password Generator"
WINDOW_SIZE = "700x800"
WINDOW_RESIZABLE = True

# Color schemes
COLORS = {
    'strong': 'green',
    'medium': 'orange',
    'weak': 'red',
    'password': 'blue',
    'bg_light': '#f0f0f0',
    'bg_white': '#ffffff'
}

# File export settings
EXPORT_FILENAME_PREFIX = "passwords"
EXPORT_FILENAME_EXTENSION = ".txt"
EXPORT_DATETIME_FORMAT = '%Y%m%d_%H%M%S'