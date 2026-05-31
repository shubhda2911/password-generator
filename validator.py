# validator.py
"""Password strength validation module"""
from config import SPECIAL_CHARS, STRONG_THRESHOLD, MEDIUM_THRESHOLD
import utils

class PasswordValidator:
    """Validates password strength and provides feedback"""
    
    def __init__(self):
        self.special_chars = SPECIAL_CHARS
    
    def check_strength(self, password):
        """
        Evaluate password strength and return detailed feedback
        
        Returns:
            tuple: (strength_level, feedback_list, score, color)
        """
        score = 0
        feedback = []
        
        # Length check
        length = len(password)
        if length >= 16:
            score += 2
            feedback.append("✓ Excellent length (16+ chars)")
        elif length >= 12:
            score += 1
            feedback.append("✓ Good length (12-15 chars)")
        else:
            feedback.append(f"✗ Password is too short ({length} chars)")
        
        # Uppercase check
        if utils.has_uppercase(password):
            score += 1
            feedback.append("✓ Contains uppercase letters")
        else:
            feedback.append("✗ Missing uppercase letters")
        
        # Lowercase check
        if utils.has_lowercase(password):
            score += 1
            feedback.append("✓ Contains lowercase letters")
        else:
            feedback.append("✗ Missing lowercase letters")
        
        # Digit check
        if utils.has_digit(password):
            score += 1
            feedback.append("✓ Contains numbers")
        else:
            feedback.append("✗ Missing numbers")
        
        # Special character check
        if utils.has_special(password, self.special_chars):
            score += 1
            feedback.append("✓ Contains special characters")
        else:
            feedback.append("✗ Missing special characters")
        
        # Variety check
        unique_chars = utils.count_unique_chars(password)
        if unique_chars >= 10:
            score += 1
            feedback.append(f"✓ Good character variety ({unique_chars} unique chars)")
        elif unique_chars >= 7:
            feedback.append(f"⚠ Average character variety ({unique_chars} unique chars)")
        else:
            feedback.append(f"✗ Low character variety ({unique_chars} unique chars)")
        
        # Determine strength level and color
        if score >= STRONG_THRESHOLD:
            strength = "🟢 STRONG"
            color = "green"
        elif score >= MEDIUM_THRESHOLD:
            strength = "🟡 MEDIUM"
            color = "orange"
        else:
            strength = "🔴 WEAK"
            color = "red"
        
        return strength, feedback, score, color
    
    def get_strength_percentage(self, password):
        """Get password strength as percentage"""
        _, _, score, _ = self.check_strength(password)
        max_score = 8  # Maximum possible score
        return (score / max_score) * 100
    
    def is_strong(self, password):
        """Check if password is strong"""
        strength, _, _, _ = self.check_strength(password)
        return "STRONG" in strength