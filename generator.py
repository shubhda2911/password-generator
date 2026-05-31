# generator.py
"""Core password generation logic"""
import random
import secrets
import string
from config import SPECIAL_CHARS, DEFAULT_VALUES
import utils

class PasswordGenerator:
    """Generates secure passwords based on user information"""
    
    def __init__(self, use_secrets=True):
        self.special_chars = SPECIAL_CHARS
        self.use_secrets = use_secrets
        self.all_chars = string.ascii_letters + string.digits + ''.join(SPECIAL_CHARS)
    
    def extract_meaningful_parts(self, user_data):
        """Extract meaningful parts from user data"""
        parts = []
        
        # Process each field with defaults if empty
        processed_data = {}
        for key, value in user_data.items():
            if not value:
                processed_data[key] = DEFAULT_VALUES.get(key, "")
            else:
                processed_data[key] = value
        
        # Extract from username
        username = processed_data['username'].lower()
        if len(username) >= 3:
            parts.append(username[:2])
            parts.append(username[-2:])
        else:
            parts.append(username)
        
        # Extract from DOB
        dob_parts = utils.parse_dob(processed_data['dob'])
        if dob_parts:
            parts.append(dob_parts['year_short'])
            parts.append(dob_parts['month'])
            parts.append(dob_parts['day'][-2:])
        
        # Extract from father's name
        father_parts = processed_data['father_name'].split()
        for name in father_parts[:2]:
            if name:
                parts.append(name[0].upper())
                if len(name) > 2:
                    parts.append(name[1:3].lower())
        
        # Extract from mother's name
        mother_parts = processed_data['mother_name'].split()
        for name in mother_parts[:2]:
            if name:
                parts.append(name[0].upper())
                if len(name) > 2:
                    parts.append(name[1:3].lower())
        
        # Extract from contact number
        contact = utils.extract_numbers(processed_data['contact'])
        if len(contact) >= 4:
            parts.append(contact[-4:])
            parts.append(contact[:2])
        elif contact:
            parts.append(contact)
        
        # Extract from friend name
        friend_parts = processed_data['friend_name'].split()
        for name in friend_parts[:2]:
            if name:
                parts.append(name[:3].lower())
                if len(name) > 3:
                    parts.append(name[-2:].upper())
        
        # Extract from pet name
        pet = processed_data['pet_name'].lower()
        parts.append(pet[:2])
        if len(pet) > 2:
            parts.append(pet[-2:])
        
        # Remove duplicates while preserving order
        seen = set()
        unique_parts = []
        for part in parts:
            if part not in seen and part:
                seen.add(part)
                unique_parts.append(part)
        
        return unique_parts
    
    def _get_random_choice(self, sequence):
        """Get random choice using either secrets or random module"""
        if self.use_secrets:
            return secrets.choice(sequence)
        return random.choice(sequence)
    
    def add_random_elements(self, base_password, target_length):
        """Add random characters to meet password requirements"""
        password = list(base_password)
        
        # Ensure at least one of each type
        char_types = {
            'upper': any(c.isupper() for c in password),
            'lower': any(c.islower() for c in password),
            'digit': any(c.isdigit() for c in password),
            'special': any(c in self.special_chars for c in password)
        }
        
        # Add missing character types
        if not char_types['upper']:
            password.append(self._get_random_choice(string.ascii_uppercase))
        if not char_types['lower']:
            password.append(self._get_random_choice(string.ascii_lowercase))
        if not char_types['digit']:
            password.append(self._get_random_choice(string.digits))
        if not char_types['special']:
            password.append(self._get_random_choice(self.special_chars))
        
        # Add random characters to reach target length
        while len(password) < target_length:
            password.append(self._get_random_choice(self.all_chars))
        
        # Shuffle the password
        random.shuffle(password)
        
        return ''.join(password)
    
    def generate_password(self, user_data, length=14):
        """Generate a single password based on user data"""
        meaningful_parts = self.extract_meaningful_parts(user_data)
        
        if not meaningful_parts:
            return self.generate_random_password(length)
        
        # Combine parts randomly
        random.shuffle(meaningful_parts)
        base_password = ''.join(meaningful_parts)
        
        # Truncate if too long (leave room for required character types)
        if len(base_password) > length - 4:
            base_password = base_password[:length-4]
        
        # Add random elements
        password = self.add_random_elements(base_password, length)
        
        return password
    
    def generate_random_password(self, length):
        """Generate a completely random password"""
        password = []
        
        # Ensure one of each type
        password.append(self._get_random_choice(string.ascii_uppercase))
        password.append(self._get_random_choice(string.ascii_lowercase))
        password.append(self._get_random_choice(string.digits))
        password.append(self._get_random_choice(self.special_chars))
        
        # Fill the rest
        for _ in range(length - 4):
            password.append(self._get_random_choice(self.all_chars))
        
        random.shuffle(password)
        return ''.join(password)
    
    def generate_multiple_passwords(self, user_data, count=5, length=14):
        """Generate multiple password options"""
        passwords = []
        for _ in range(count):
            password = self.generate_password(user_data, length)
            passwords.append(password)
        return passwords