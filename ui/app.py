import tkinter as tk
from tkinter import ttk

from services.password_generator import PasswordGenerator
from services.encryption_manager import EncryptionManager
from services.password_storage import PasswordStorage
from services.clipboard_manager import ClipboardManager
from ui.dashboard import DashboardView
from ui.generator import GeneratorView
from ui.vault import VaultView


class PasswordManagerApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("🔐 Password Manager")
        self.root.geometry("900x600")
        self.root.minsize(800, 500)

        self.generator_service = PasswordGenerator()
        self.encryption_service = EncryptionManager()
        self.storage_service = PasswordStorage(self.encryption_service)
        self.clipboard_service = ClipboardManager(root)

        self._setup_styles()
        self._create_layout()
        self._create_views()
        self._show_view("dashboard")

    def _setup_styles(self) -> None:
        style = ttk.Style()
        style.theme_use("clam")

        style.configure("Sidebar.TFrame", background="#2c3e50")
        style.configure("Sidebar.TButton", 
            background="#2c3e50", foreground="white",
            font=("Segoe UI", 11), padding=15,
            borderwidth=0, focuscolor="none")
        style.map("Sidebar.TButton",
            background=[("active", "#34495e"), ("pressed", "#1a252f")],
            foreground=[("active", "white")])
        style.configure("Sidebar.TLabel", background="#2c3e50", foreground="white", font=("Segoe UI", 14, "bold"))
        style.configure("Content.TFrame", background="#ecf0f1")
        style.configure("Card.TFrame", background="white", relief="flat", borderwidth=1)
        style.configure("Title.TLabel", font=("Segoe UI", 18, "bold"), foreground="#2c3e50", background="#ecf0f1")
        style.configure("Subtitle.TLabel", font=("Segoe UI", 11), foreground="#7f8c8d", background="#ecf0f1")
        style.configure("Primary.TButton", font=("Segoe UI", 10, "bold"), padding=10)
        style.configure("Secondary.TButton", font=("Segoe UI", 10), padding=8)
        style.configure("TEntry", font=("Segoe UI", 10), padding=5)
        style.configure("TCheckbutton", font=("Segoe UI", 10), background="white")
        style.configure("TLabel", font=("Segoe UI", 10), background="white")
        style.configure("Header.TLabel", font=("Segoe UI", 14, "bold"), foreground="#2c3e50", background="white")
        style.configure("Treeview", font=("Segoe UI", 10), rowheight=30)
        style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"))
        style.map("Treeview", background=[("selected", "#3498db")])

    def _create_layout(self) -> None:
        self.sidebar = ttk.Frame(self.root, style="Sidebar.TFrame", width=200)
        self.sidebar.pack(side=tk.LEFT, fill=tk.Y)
        self.sidebar.pack_propagate(False)

        self.content = ttk.Frame(self.root, style="Content.TFrame")
        self.content.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self._create_sidebar()

    def _create_sidebar(self) -> None:
        logo_frame = ttk.Frame(self.sidebar, style="Sidebar.TFrame")
        logo_frame.pack(fill=tk.X, pady=(30, 20), padx=20)
        ttk.Label(logo_frame, text="🔐 Password Manager", style="Sidebar.TLabel").pack()

        nav_items = [
            ("📊 Dashboard", "dashboard"),
            ("🔑 Vault", "vault"),
            ("⚡ Generator", "generator"),
            ("⚙️ Settings", "settings"),
        ]

        self.nav_buttons = {}
        for label, view_name in nav_items:
            btn = ttk.Button(
                self.sidebar,
                text=label,
                style="Sidebar.TButton",
                command=lambda v=view_name: self._show_view(v),
            )
            btn.pack(fill=tk.X, padx=10, pady=3)
            self.nav_buttons[view_name] = btn

        self._update_active_nav("dashboard")

    def _create_views(self) -> None:
        self.views = {
            "dashboard": DashboardView(self.content, self),
            "vault": VaultView(self.content, self),
            "generator": GeneratorView(self.content, self),
            "settings": ttk.Frame(self.content, style="Content.TFrame"),
        }
        for view in self.views.values():
            view.pack(fill=tk.BOTH, expand=True)
            view.pack_forget()

    def _show_view(self, view_name: str) -> None:
        for view in self.views.values():
            view.pack_forget()
        if view_name in self.views:
            self.views[view_name].pack(fill=tk.BOTH, expand=True)
            if hasattr(self.views[view_name], "on_show"):
                self.views[view_name].on_show()
        self._update_active_nav(view_name)

    def _update_active_nav(self, active_view: str) -> None:
        for name, btn in self.nav_buttons.items():
            if name == active_view:
                btn.state(["pressed"])
            else:
                btn.state(["!pressed"])

    def refresh_vault(self) -> None:
        if "vault" in self.views and hasattr(self.views["vault"], "refresh"):
            self.views["vault"].refresh()