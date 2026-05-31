# gui.py
"""GUI interface for the password generator"""
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from datetime import datetime
import pyperclip
import utils
from generator import PasswordGenerator
from validator import PasswordValidator
from config import *

class PasswordGeneratorGUI:
    """Main GUI class for the password generator application"""
    
    def __init__(self, root):
        self.root = root
        self.root.title(WINDOW_TITLE)
        self.root.geometry(WINDOW_SIZE)
        self.root.resizable(WINDOW_RESIZABLE, WINDOW_RESIZABLE)
        self.root.configure(bg=COLORS['bg_light'])
        
        # Initialize components
        self.generator = PasswordGenerator(use_secrets=True)
        self.validator = PasswordValidator()
        
        # Variables
        self.username_var = tk.StringVar()
        self.dob_var = tk.StringVar()
        self.father_name_var = tk.StringVar()
        self.mother_name_var = tk.StringVar()
        self.contact_var = tk.StringVar()
        self.friend_name_var = tk.StringVar()
        self.pet_name_var = tk.StringVar()
        self.password_length_var = tk.IntVar(value=DEFAULT_PASSWORD_LENGTH)
        self.password_count_var = tk.IntVar(value=DEFAULT_PASSWORD_COUNT)
        self.use_secrets_var = tk.BooleanVar(value=True)
        
        # Create GUI
        self.create_widgets()
        self.center_window()
    
    def center_window(self):
        """Center the window on screen"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
    
    def create_widgets(self):
        """Create all GUI widgets"""
        
        # Main container
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_label = ttk.Label(main_frame, text=WINDOW_TITLE, 
                                font=('Arial', 20, 'bold'))
        title_label.pack(pady=10)
        
        # Create notebook for tabs
        notebook = ttk.Notebook(main_frame)
        notebook.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Tab 1: Input Form
        input_frame = ttk.Frame(notebook, padding="10")
        notebook.add(input_frame, text="📝 Input Information")
        self.create_input_form(input_frame)
        
        # Tab 2: Generated Passwords
        self.output_frame = ttk.Frame(notebook, padding="10")
        notebook.add(self.output_frame, text="🔑 Generated Passwords")
        self.create_output_area()
        
        # Tab 3: Advanced Settings
        settings_frame = ttk.Frame(notebook, padding="10")
        notebook.add(settings_frame, text="⚙️ Settings")
        self.create_settings_tab(settings_frame)
        
        # Buttons frame
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=20)
        
        # Generate buttons
        ttk.Button(button_frame, text="Generate Single Password", 
                  command=self.generate_single_password,
                  style='Accent.TButton').pack(side=tk.LEFT, padx=5, expand=True)
        
        ttk.Button(button_frame, text="Generate Multiple Passwords", 
                  command=self.generate_multiple_passwords,
                  style='Accent.TButton').pack(side=tk.LEFT, padx=5, expand=True)
        
        ttk.Button(button_frame, text="Clear All", 
                  command=self.clear_all).pack(side=tk.LEFT, padx=5, expand=True)
    
    def create_input_form(self, parent):
        """Create the input form with scrollable area"""
        
        # Create canvas with scrollbar
        canvas = tk.Canvas(parent, borderwidth=0, highlightthickness=0)
        scrollbar = ttk.Scrollbar(parent, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Input fields
        fields = [
            ("👤 Username:", self.username_var),
            ("📅 Date of Birth (DD/MM/YYYY):", self.dob_var),
            ("👨 Father's Name:", self.father_name_var),
            ("👩 Mother's Name:", self.mother_name_var),
            ("📞 Contact Number:", self.contact_var),
            ("💝 Girlfriend/Close Friend Name:", self.friend_name_var),
            ("🐾 Pet Name:", self.pet_name_var)
        ]
        
        for label, var in fields:
            frame = ttk.Frame(scrollable_frame)
            frame.pack(fill=tk.X, pady=8)
            
            ttk.Label(frame, text=label, font=('Arial', 10)).pack(side=tk.LEFT, padx=5)
            
            entry = ttk.Entry(frame, textvariable=var, font=('Arial', 10), width=40)
            entry.pack(side=tk.RIGHT, padx=5, expand=True, fill=tk.X)
        
        # Tips section
        tips_text = """
        ℹ️ Tips:
        • All fields are optional - defaults will be used if empty
        • For DOB, use format: DD/MM/YYYY
        • Contact number should include country code if available
        • The more information you provide, the more personalized your password will be
        """
        
        tips_label = ttk.Label(scrollable_frame, text=tips_text, 
                               font=('Arial', 9), foreground='gray',
                               justify=tk.LEFT)
        tips_label.pack(pady=20, padx=10, anchor=tk.W)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
    
    def create_output_area(self):
        """Create the output area for displaying passwords"""
        
        # Password display area
        self.password_display = scrolledtext.ScrolledText(
            self.output_frame, 
            height=15, 
            width=60,
            font=('Courier', 11),
            wrap=tk.WORD,
            bg=COLORS['bg_white']
        )
        self.password_display.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Button frame
        action_frame = ttk.Frame(self.output_frame)
        action_frame.pack(fill=tk.X, pady=5)
        
        ttk.Button(action_frame, text="Copy to Clipboard", 
                  command=self.copy_to_clipboard).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(action_frame, text="Clear Output", 
                  command=self.clear_output).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(action_frame, text="Export to File", 
                  command=self.export_to_file).pack(side=tk.LEFT, padx=5)
    
    def create_settings_tab(self, parent):
        """Create advanced settings tab"""
        
        # Password length setting
        length_frame = ttk.LabelFrame(parent, text="Password Length", padding="10")
        length_frame.pack(fill=tk.X, pady=10)
        
        ttk.Label(length_frame, 
                 text=f"Select length ({MIN_PASSWORD_LENGTH}-{MAX_PASSWORD_LENGTH} characters):"
                 ).pack(anchor=tk.W)
        
        length_scale = ttk.Scale(length_frame, from_=MIN_PASSWORD_LENGTH, 
                                 to=MAX_PASSWORD_LENGTH, 
                                 variable=self.password_length_var,
                                 orient=tk.HORIZONTAL, length=300)
        length_scale.pack(pady=5)
        
        length_value_label = ttk.Label(length_frame, 
                                       textvariable=self.password_length_var)
        length_value_label.pack()
        
        # Password count setting
        count_frame = ttk.LabelFrame(parent, text="Multiple Passwords", padding="10")
        count_frame.pack(fill=tk.X, pady=10)
        
        ttk.Label(count_frame, text="Number of passwords to generate (1-10):"
                 ).pack(anchor=tk.W)
        
        count_spinbox = ttk.Spinbox(count_frame, from_=1, to=10, 
                                    textvariable=self.password_count_var,
                                    width=10)
        count_spinbox.pack(pady=5)
        
        # Special characters setting
        special_frame = ttk.LabelFrame(parent, text="Special Characters", padding="10")
        special_frame.pack(fill=tk.X, pady=10)
        
        ttk.Label(special_frame, text="Available special characters:").pack(anchor=tk.W)
        ttk.Label(special_frame, text=' '.join(SPECIAL_CHARS), 
                 font=('Courier', 12)).pack(pady=5)
        
        # Security setting
        ttk.Checkbutton(special_frame, 
                       text="Use cryptographically secure random generation", 
                       variable=self.use_secrets_var).pack(anchor=tk.W, pady=5)
        
        # Update generator when setting changes
        def update_security():
            self.generator.use_secrets = self.use_secrets_var.get()
        
        self.use_secrets_var.trace('w', lambda *args: update_security())
    
    def get_user_data(self):
        """Collect and sanitize user data from input fields"""
        return {
            'username': utils.sanitize_input(self.username_var.get()),
            'dob': utils.sanitize_input(self.dob_var.get()),
            'father_name': utils.format_name(self.father_name_var.get()),
            'mother_name': utils.format_name(self.mother_name_var.get()),
            'contact': utils.sanitize_input(self.contact_var.get()),
            'friend_name': utils.format_name(self.friend_name_var.get()),
            'pet_name': utils.format_name(self.pet_name_var.get())
        }
    
    def generate_single_password(self):
        """Generate a single password and display it"""
        user_data = self.get_user_data()
        length = self.password_length_var.get()
        
        password = self.generator.generate_password(user_data, length)
        strength, feedback, score, color = self.validator.check_strength(password)
        
        # Clear and display
        self.clear_output()
        self.display_single_password(password, strength, feedback, score, color)
    
    def display_single_password(self, password, strength, feedback, score, color):
        """Display a single password with formatting"""
        
        self.password_display.insert(tk.END, "🔑 GENERATED PASSWORD\n", "header")
        self.password_display.insert(tk.END, "=" * 50 + "\n\n", "separator")
        self.password_display.insert(tk.END, f"{password}\n\n", "password")
        self.password_display.insert(tk.END, f"STRENGTH: {strength} (Score: {score}/8)\n", 
                                     "strength")
        self.password_display.insert(tk.END, "-" * 40 + "\n", "separator")
        self.password_display.insert(tk.END, "\n📊 DETAILED FEEDBACK:\n", "subheader")
        
        for item in feedback:
            self.password_display.insert(tk.END, f"  {item}\n", "feedback")
        
        # Configure tags
        self.password_display.tag_config("header", font=("Arial", 12, "bold"))
        self.password_display.tag_config("subheader", font=("Arial", 10, "bold"))
        self.password_display.tag_config("password", font=("Courier", 14, "bold"), 
                                        foreground=COLORS['password'])
        self.password_display.tag_config("strength", font=("Arial", 10, "bold"), 
                                        foreground=color)
        self.password_display.tag_config("separator", font=("Arial", 8))
        self.password_display.tag_config("feedback", font=("Arial", 9))
    
    def generate_multiple_passwords(self):
        """Generate multiple passwords and display them"""
        user_data = self.get_user_data()
        length = self.password_length_var.get()
        count = self.password_count_var.get()
        
        passwords = self.generator.generate_multiple_passwords(user_data, count, length)
        
        # Clear and display
        self.clear_output()
        self.display_multiple_passwords(passwords)
    
    def display_multiple_passwords(self, passwords):
        """Display multiple passwords with formatting"""
        
        self.password_display.insert(tk.END, f"🔑 GENERATED {len(passwords)} PASSWORDS\n", 
                                     "header")
        self.password_display.insert(tk.END, "=" * 50 + "\n\n", "separator")
        
        for i, password in enumerate(passwords, 1):
            strength, feedback, score, color = self.validator.check_strength(password)
            
            self.password_display.insert(tk.END, f"Option {i}:\n", "option_header")
            self.password_display.insert(tk.END, f"  {password}\n", "password_option")
            self.password_display.insert(tk.END, 
                f"  Strength: {strength} (Score: {score}/8)\n\n", "strength_option")
            
            # Configure tags for this option
            self.password_display.tag_config("option_header", font=("Arial", 10, "bold"))
            self.password_display.tag_config("password_option", 
                                            font=("Courier", 11), 
                                            foreground=COLORS['password'])
            self.password_display.tag_config("strength_option", 
                                            font=("Arial", 9), 
                                            foreground=color)
        
        self.password_display.insert(tk.END, "=" * 50 + "\n", "separator")
    
    def copy_to_clipboard(self):
        """Copy the generated password(s) to clipboard"""
        try:
            content = self.password_display.get("1.0", tk.END).strip()
            if content:
                # Extract just the passwords
                passwords = []
                for line in content.split('\n'):
                    line = line.strip()
                    # Check if line contains a password (length >= 12 and no special markers)
                    if (len(line) >= MIN_PASSWORD_LENGTH and 
                        not line.startswith('=') and 
                        not line.startswith('-') and
                        not any(word in line for word in ['STRENGTH:', 'Score:', 'Strength:', 'Option'])):
                        passwords.append(line)
                
                if passwords:
                    to_copy = '\n'.join(passwords)
                    pyperclip.copy(to_copy)
                    messagebox.showinfo("Success", "Passwords copied to clipboard!")
                else:
                    messagebox.showwarning("Warning", "No passwords to copy!")
            else:
                messagebox.showwarning("Warning", "No content to copy!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to copy: {str(e)}")
    
    def export_to_file(self):
        """Export generated passwords to a file"""
        try:
            content = self.password_display.get("1.0", tk.END).strip()
            if content:
                filename = utils.generate_export_filename()
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(content)
                messagebox.showinfo("Success", f"Passwords exported to {filename}")
            else:
                messagebox.showwarning("Warning", "No content to export!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to export: {str(e)}")
    
    def clear_output(self):
        """Clear the password display area"""
        self.password_display.delete("1.0", tk.END)
    
    def clear_all(self):
        """Clear all input fields and output"""
        self.username_var.set("")
        self.dob_var.set("")
        self.father_name_var.set("")
        self.mother_name_var.set("")
        self.contact_var.set("")
        self.friend_name_var.set("")
        self.pet_name_var.set("")
        self.clear_output()
        self.password_length_var.set(DEFAULT_PASSWORD_LENGTH)
        self.password_count_var.set(DEFAULT_PASSWORD_COUNT)
        messagebox.showinfo("Success", "All fields cleared!")