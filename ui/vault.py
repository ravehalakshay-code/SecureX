import tkinter as tk
from tkinter import ttk, messagebox, simpledialog

from models.password_entry import PasswordEntry


class VaultView(ttk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, style="Content.TFrame")
        self.app = app
        self.selected_index = None
        self._prefill_password = None
        self._create_widgets()

    def _create_widgets(self) -> None:
        header = ttk.Frame(self, style="Content.TFrame")
        header.pack(fill=tk.X, padx=30, pady=(30, 10))
        
        title_frame = ttk.Frame(header, style="Content.TFrame")
        title_frame.pack(fill=tk.X)
        ttk.Label(title_frame, text="Password Vault", style="Title.TLabel").pack(side=tk.LEFT)
        
        ttk.Button(
            title_frame,
            text="➕ Add Entry",
            style="Primary.TButton",
            command=self._show_add_dialog,
        ).pack(side=tk.RIGHT)

        search_frame = ttk.Frame(header, style="Content.TFrame")
        search_frame.pack(fill=tk.X, pady=(10, 0))
        ttk.Label(search_frame, text="🔍 Search:", background="#ecf0f1").pack(side=tk.LEFT, padx=(0, 10))
        self.search_var = tk.StringVar()
        self.search_var.trace_add("write", lambda *args: self._filter_list())
        ttk.Entry(search_frame, textvariable=self.search_var, width=40).pack(side=tk.LEFT)

        list_frame = ttk.Frame(self, style="Content.TFrame")
        list_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=(10, 30))

        columns = ("website", "username", "password")
        self.tree = ttk.Treeview(list_frame, columns=columns, show="headings", selectmode="browse")
        self.tree.heading("website", text="Website / App")
        self.tree.heading("username", text="Username / Email")
        self.tree.heading("password", text="Password")
        self.tree.column("website", width=300, minwidth=200)
        self.tree.column("username", width=250, minwidth=150)
        self.tree.column("password", width=200, minwidth=150)
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.tree.bind("<<TreeviewSelect>>", self._on_select)

        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.tree.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.action_frame = ttk.Frame(self, style="Content.TFrame", padding=(30, 0, 30, 30))
        self.action_frame.pack(fill=tk.X, side=tk.BOTTOM)
        self.action_frame.pack_forget()

        ttk.Button(
            self.action_frame,
            text="📋 Copy Username",
            style="Secondary.TButton",
            command=lambda: self._copy_field("username"),
        ).pack(side=tk.LEFT, padx=5, ipadx=10, ipady=5)

        ttk.Button(
            self.action_frame,
            text="📋 Copy Password",
            style="Primary.TButton",
            command=lambda: self._copy_field("password"),
        ).pack(side=tk.LEFT, padx=5, ipadx=10, ipady=5)

        ttk.Button(
            self.action_frame,
            text="✏️ Edit",
            style="Secondary.TButton",
            command=self._edit_entry,
        ).pack(side=tk.LEFT, padx=5, ipadx=10, ipady=5)

        ttk.Button(
            self.action_frame,
            text="🗑️ Delete",
            style="Secondary.TButton",
            command=self._delete_entry,
        ).pack(side=tk.LEFT, padx=5, ipadx=10, ipady=5)

    def on_show(self) -> None:
        self.refresh()
        if self._prefill_password:
            self._show_add_dialog(prefill_password=self._prefill_password)
            self._prefill_password = None

    def prefill_password(self, password: str) -> None:
        self._prefill_password = password

    def refresh(self) -> None:
        self._filter_list()

    def _filter_list(self) -> None:
        query = self.search_var.get().strip()
        entries = self.app.storage_service.search(query) if query else self.app.storage_service.get_all()

        for item in self.tree.get_children():
            self.tree.delete(item)

        for idx, entry in enumerate(entries):
            masked_pw = "•" * len(entry.password) if entry.password else ""
            self.tree.insert("", tk.END, iid=str(idx), values=(entry.website, entry.username, masked_pw))

        self._hide_actions()

    def _on_select(self, event) -> None:
        selection = self.tree.selection()
        if selection:
            self.selected_index = int(selection[0])
            self._show_actions()
        else:
            self.selected_index = None
            self._hide_actions()

    def _show_actions(self) -> None:
        self.action_frame.pack(fill=tk.X, side=tk.BOTTOM, pady=(10, 0))

    def _hide_actions(self) -> None:
        self.action_frame.pack_forget()

    def _copy_field(self, field: str) -> None:
        if self.selected_index is None:
            return
        entries = self.app.storage_service.get_all()
        if self.selected_index < len(entries):
            entry = entries[self.selected_index]
            value = getattr(entry, field, "")
            if value:
                self.app.clipboard_service.copy(value, lambda: None)
                messagebox.showinfo("Copied", f"{field.capitalize()} copied to clipboard!")

    def _show_add_dialog(self, prefill_password: str = None) -> None:
        dialog = EntryDialog(self, "Add Password Entry", prefill_password)
        if dialog.result:
            entry = PasswordEntry(
                website=dialog.result["website"],
                username=dialog.result["username"],
                password=dialog.result["password"],
                notes=dialog.result.get("notes", ""),
            )
            self.app.storage_service.add(entry)
            self.refresh()
            messagebox.showinfo("Success", "Password entry added!")

    def _edit_entry(self) -> None:
        if self.selected_index is None:
            return
        entries = self.app.storage_service.get_all()
        if self.selected_index >= len(entries):
            return
        entry = entries[self.selected_index]
        dialog = EntryDialog(self, "Edit Password Entry", entry.password, entry)
        if dialog.result:
            updated = PasswordEntry(
                website=dialog.result["website"],
                username=dialog.result["username"],
                password=dialog.result["password"],
                notes=dialog.result.get("notes", ""),
            )
            self.app.storage_service.update(self.selected_index, updated)
            self.refresh()
            messagebox.showinfo("Success", "Password entry updated!")

    def _delete_entry(self) -> None:
        if self.selected_index is None:
            return
        if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this entry?"):
            self.app.storage_service.delete(self.selected_index)
            self.refresh()
            messagebox.showinfo("Deleted", "Password entry deleted!")


class EntryDialog:
    def __init__(self, parent, title, prefill_password=None, entry=None):
        self.result = None
        self.entry = entry

        self.dialog = tk.Toplevel(parent)
        self.dialog.title(title)
        self.dialog.geometry("450x400")
        self.dialog.resizable(False, False)
        self.dialog.transient(parent)
        self.dialog.grab_set()

        self.dialog.update_idletasks()
        x = parent.winfo_rootx() + (parent.winfo_width() // 2) - 225
        y = parent.winfo_rooty() + (parent.winfo_height() // 2) - 200
        self.dialog.geometry(f"+{x}+{y}")

        self._create_widgets(prefill_password)
        self.dialog.wait_window()

    def _create_widgets(self, prefill_password) -> None:
        frame = ttk.Frame(self.dialog, padding=20)
        frame.pack(fill=tk.BOTH, expand=True)

        fields = [
            ("Website / App", "website"),
            ("Username / Email", "username"),
            ("Password", "password"),
            ("Notes (optional)", "notes"),
        ]

        self.vars = {}
        for label, key in fields:
            ttk.Label(frame, text=label, font=("Segoe UI", 10)).pack(anchor=tk.W, pady=(10, 2))
            var = tk.StringVar()
            if self.entry and hasattr(self.entry, key):
                var.set(getattr(self.entry, key))
            elif key == "password" and prefill_password:
                var.set(prefill_password)
            self.vars[key] = var
            if key == "password":
                entry_widget = ttk.Entry(frame, textvariable=var, show="•", font=("Segoe UI", 10))
            else:
                entry_widget = ttk.Entry(frame, textvariable=var, font=("Segoe UI", 10))
            entry_widget.pack(fill=tk.X, ipady=4)

        btn_frame = ttk.Frame(frame)
        btn_frame.pack(fill=tk.X, pady=(20, 0))

        ttk.Button(btn_frame, text="Cancel", command=self._cancel).pack(side=tk.RIGHT, padx=5, ipadx=20, ipady=5)
        ttk.Button(btn_frame, text="Save", style="Primary.TButton", command=self._save).pack(side=tk.RIGHT, ipadx=20, ipady=5)

    def _save(self) -> None:
        website = self.vars["website"].get().strip()
        username = self.vars["username"].get().strip()
        password = self.vars["password"].get()

        if not website or not username or not password:
            messagebox.showerror("Error", "Website, username, and password are required")
            return

        self.result = {
            "website": website,
            "username": username,
            "password": password,
            "notes": self.vars["notes"].get().strip(),
        }
        self.dialog.destroy()

    def _cancel(self) -> None:
        self.dialog.destroy()