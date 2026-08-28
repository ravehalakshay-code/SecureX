import tkinter as tk
from tkinter import ttk


class DashboardView(ttk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, style="Content.TFrame")
        self.app = app
        self._create_widgets()

    def _create_widgets(self) -> None:
        header = ttk.Frame(self, style="Content.TFrame")
        header.pack(fill=tk.X, padx=30, pady=(30, 20))
        ttk.Label(header, text="Dashboard", style="Title.TLabel").pack(anchor=tk.W)
        ttk.Label(header, text="Overview of your password vault", style="Subtitle.TLabel").pack(anchor=tk.W)

        stats_frame = ttk.Frame(self, style="Content.TFrame")
        stats_frame.pack(fill=tk.X, padx=30, pady=10)

        self.total_card = self._create_stat_card(stats_frame, "Total Entries", "0", "#3498db")
        self.total_card.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))

        self.recent_card = self._create_stat_card(stats_frame, "Recently Added", "-", "#2ecc71")
        self.recent_card.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)

        self.categories_card = self._create_stat_card(stats_frame, "Unique Sites", "0", "#9b59b6")
        self.categories_card.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(10, 0))

        quick_actions = ttk.Frame(self, style="Content.TFrame")
        quick_actions.pack(fill=tk.X, padx=30, pady=(30, 10))
        ttk.Label(quick_actions, text="Quick Actions", style="Header.TLabel").pack(anchor=tk.W)

        actions_frame = ttk.Frame(quick_actions, style="Content.TFrame")
        actions_frame.pack(fill=tk.X, pady=10)

        ttk.Button(
            actions_frame,
            text="➕  Add New Entry",
            style="Primary.TButton",
            command=lambda: self.app._show_view("vault"),
        ).pack(side=tk.LEFT, padx=(0, 10), ipadx=20, ipady=10)

        ttk.Button(
            actions_frame,
            text="⚡  Generate Password",
            style="Primary.TButton",
            command=lambda: self.app._show_view("generator"),
        ).pack(side=tk.LEFT, padx=5, ipadx=20, ipady=10)

        recent_frame = ttk.Frame(self, style="Content.TFrame")
        recent_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=(20, 30))
        ttk.Label(recent_frame, text="Recent Entries", style="Header.TLabel").pack(anchor=tk.W)

        self.recent_list = ttk.Treeview(
            recent_frame,
            columns=("website", "username", "updated"),
            show="headings",
            height=6,
        )
        self.recent_list.heading("website", text="Website")
        self.recent_list.heading("username", text="Username")
        self.recent_list.heading("updated", text="Last Updated")
        self.recent_list.column("website", width=250)
        self.recent_list.column("username", width=200)
        self.recent_list.column("updated", width=150)
        self.recent_list.pack(fill=tk.BOTH, expand=True, pady=10)

        scrollbar = ttk.Scrollbar(recent_frame, orient=tk.VERTICAL, command=self.recent_list.yview)
        self.recent_list.configure(yscrollcommand=scrollbar.set)

    def _create_stat_card(self, parent, title, value, color) -> ttk.Frame:
        card = ttk.Frame(parent, style="Card.TFrame", padding=20)
        ttk.Label(card, text=title, font=("Segoe UI", 10), foreground="#7f8c8d", background="white").pack(anchor=tk.W)
        value_label = ttk.Label(card, text=value, font=("Segoe UI", 24, "bold"), foreground=color, background="white")
        value_label.pack(anchor=tk.W, pady=(5, 0))
        card.value_label = value_label
        return card

    def on_show(self) -> None:
        self.refresh()

    def refresh(self) -> None:
        entries = self.app.storage_service.get_all()
        self.total_card.value_label.config(text=str(len(entries)))

        unique_sites = len(set(e.website for e in entries))
        self.categories_card.value_label.config(text=str(unique_sites))

        if entries:
            recent = entries[-1]
            self.recent_card.value_label.config(text=recent.website)
        else:
            self.recent_card.value_label.config(text="-")

        for item in self.recent_list.get_children():
            self.recent_list.delete(item)

        for entry in reversed(entries[-5:]):
            self.recent_list.insert("", tk.END, values=(entry.website, entry.username, "Just now"))