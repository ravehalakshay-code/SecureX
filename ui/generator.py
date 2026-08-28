import tkinter as tk
from tkinter import ttk, messagebox

from config import DEFAULT_PASSWORD_LENGTH
from services.password_generator import PasswordGenerator


class GeneratorView(ttk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, style="Content.TFrame")
        self.app = app
        self.generator = app.generator_service
        self.generated_password = tk.StringVar()
        self._create_widgets()

    def _create_widgets(self) -> None:
        header = ttk.Frame(self, style="Content.TFrame")
        header.pack(fill=tk.X, padx=30, pady=(30, 20))
        ttk.Label(header, text="Password Generator", style="Title.TLabel").pack(anchor=tk.W)
        ttk.Label(header, text="Generate cryptographically secure passwords", style="Subtitle.TLabel").pack(anchor=tk.W)

        main_frame = ttk.Frame(self, style="Content.TFrame")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=10)

        left_panel = ttk.Frame(main_frame, style="Card.TFrame", padding=25)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 15))

        ttk.Label(left_panel, text="Length", style="Header.TLabel").pack(anchor=tk.W, pady=(0, 5))
        length_frame = ttk.Frame(left_panel, style="Card.TFrame")
        length_frame.pack(fill=tk.X, pady=(0, 20))

        self.length_var = tk.IntVar(value=DEFAULT_PASSWORD_LENGTH)
        self.length_scale = ttk.Scale(
            length_frame,
            from_=4,
            to=64,
            variable=self.length_var,
            orient=tk.HORIZONTAL,
            command=self._on_length_change,
        )
        self.length_scale.pack(side=tk.LEFT, fill=tk.X, expand=True)

        self.length_label = ttk.Label(length_frame, text=f"{DEFAULT_PASSWORD_LENGTH}", font=("Segoe UI", 12, "bold"), background="white")
        self.length_label.pack(side=tk.LEFT, padx=(15, 0))

        ttk.Label(left_panel, text="Character Types", style="Header.TLabel").pack(anchor=tk.W, pady=(10, 5))

        self.char_vars = {}
        char_options = [
            ("uppercase", "Uppercase (A-Z)", True),
            ("lowercase", "Lowercase (a-z)", True),
            ("digits", "Numbers (0-9)", True),
            ("symbols", "Symbols (!@#$...)", True),
        ]

        for char_type, label, default in char_options:
            var = tk.BooleanVar(value=default)
            self.char_vars[char_type] = var
            cb = ttk.Checkbutton(
                left_panel,
                text=label,
                variable=var,
                command=self._on_char_type_change,
            )
            cb.pack(anchor=tk.W, pady=3)

        ttk.Button(
            left_panel,
            text="🎲 Generate Password",
            style="Primary.TButton",
            command=self._generate_password,
        ).pack(fill=tk.X, pady=(25, 10), ipady=10)

        ttk.Button(
            left_panel,
            text="💾 Save to Vault",
            style="Secondary.TButton",
            command=self._save_to_vault,
        ).pack(fill=tk.X, ipady=8)

        right_panel = ttk.Frame(main_frame, style="Card.TFrame", padding=25)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(15, 0))

        ttk.Label(right_panel, text="Generated Password", style="Header.TLabel").pack(anchor=tk.W, pady=(0, 10))

        self.password_display = ttk.Entry(
            right_panel,
            textvariable=self.generated_password,
            font=("Consolas", 14),
            justify="center",
            state="readonly",
        )
        self.password_display.pack(fill=tk.X, pady=(0, 15), ipady=8)

        btn_frame = ttk.Frame(right_panel, style="Card.TFrame")
        btn_frame.pack(fill=tk.X)

        self.copy_btn = ttk.Button(
            btn_frame,
            text="📋 Copy to Clipboard",
            style="Primary.TButton",
            command=self._copy_password,
            state=tk.DISABLED,
        )
        self.copy_btn.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5), ipady=8)

        ttk.Button(
            btn_frame,
            text="🔄 Regenerate",
            style="Secondary.TButton",
            command=self._generate_password,
        ).pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(5, 0), ipady=8)

        strength_frame = ttk.Frame(right_panel, style="Card.TFrame")
        strength_frame.pack(fill=tk.X, pady=(20, 0))
        ttk.Label(strength_frame, text="Strength:", font=("Segoe UI", 10), background="white").pack(side=tk.LEFT)
        self.strength_label = ttk.Label(strength_frame, text="-", font=("Segoe UI", 10, "bold"), foreground="#e74c3c", background="white")
        self.strength_label.pack(side=tk.LEFT, padx=(5, 0))

    def _on_length_change(self, value) -> None:
        length = int(float(value))
        self.length_label.config(text=str(length))
        self.generator.set_length(length)

    def _on_char_type_change(self) -> None:
        for char_type, var in self.char_vars.items():
            self.generator.set_char_type(char_type, var.get())
        if any(var.get() for var in self.char_vars.values()):
            self._generate_password()

    def _generate_password(self) -> None:
        try:
            password = self.generator.generate()
            self.generated_password.set(password)
            self.copy_btn.config(state=tk.NORMAL)
            self._update_strength(password)
        except ValueError as e:
            messagebox.showerror("Error", str(e))

    def _update_strength(self, password: str) -> None:
        length = len(password)
        has_upper = any(c.isupper() for c in password)
        has_lower = any(c.islower() for c in password)
        has_digit = any(c.isdigit() for c in password)
        has_symbol = any(not c.isalnum() for c in password)

        score = 0
        if length >= 12: score += 2
        elif length >= 8: score += 1
        if has_upper: score += 1
        if has_lower: score += 1
        if has_digit: score += 1
        if has_symbol: score += 1

        if score >= 5:
            text, color = "Very Strong", "#27ae60"
        elif score >= 4:
            text, color = "Strong", "#2ecc71"
        elif score >= 3:
            text, color = "Medium", "#f39c12"
        elif score >= 2:
            text, color = "Weak", "#e67e22"
        else:
            text, color = "Very Weak", "#e74c3c"

        self.strength_label.config(text=text, foreground=color)

    def _copy_password(self) -> None:
        password = self.generated_password.get()
        if password:
            self.app.clipboard_service.copy(password, self._on_cleared)
            self.copy_btn.config(text="✅ Copied!", state=tk.DISABLED)

    def _on_cleared(self) -> None:
        self.copy_btn.config(text="📋 Copy to Clipboard", state=tk.NORMAL)

    def _save_to_vault(self) -> None:
        password = self.generated_password.get()
        if not password:
            messagebox.showwarning("Warning", "Generate a password first")
            return
        self.app._show_view("vault")
        if hasattr(self.app.views["vault"], "prefill_password"):
            self.app.views["vault"].prefill_password(password)