import pyperclip
import tkinter as tk
from config import CLIPBOARD_CLEAR_DELAY


class ClipboardManager:
    def __init__(self, root: tk.Tk):
        self.root = root
        self._clear_job = None

    def copy(self, text: str, on_cleared: callable = None) -> None:
        pyperclip.copy(text)
        if self._clear_job:
            self.root.after_cancel(self._clear_job)
        self._clear_job = self.root.after(
            CLIPBOARD_CLEAR_DELAY,
            lambda: self._clear_clipboard(on_cleared),
        )

    def _clear_clipboard(self, callback: callable = None) -> None:
        try:
            pyperclip.copy("")
        except Exception:
            pass
        self._clear_job = None
        if callback:
            callback()

    def cancel_clear(self) -> None:
        if self._clear_job:
            self.root.after_cancel(self._clear_job)
            self._clear_job = None