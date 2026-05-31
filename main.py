# main.py
"""Main entry point for the Secure Password Generator application"""
import sys
import subprocess
import tkinter as tk
from gui import PasswordGeneratorGUI

def check_dependencies():
    """Check and install required dependencies"""
    required_packages = ['pyperclip']
    
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            print(f"Installing {package}...")
            subprocess.check_call([sys.executable, '-m', 'pip', 'install', package])

def main():
    """Main function to run the application"""
    try:
        # Check dependencies
        check_dependencies()
        
        # Create and run the GUI
        root = tk.Tk()
        app = PasswordGeneratorGUI(root)
        
        # Set window protocol
        root.protocol("WM_DELETE_WINDOW", root.quit)
        
        # Start the application
        root.mainloop()
        
    except KeyboardInterrupt:
        print("\nApplication terminated by user.")
    except Exception as e:
        print(f"\nAn error occurred: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()