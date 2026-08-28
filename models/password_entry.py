from dataclasses import dataclass, asdict
from typing import Optional


@dataclass
class PasswordEntry:
    website: str
    username: str
    password: str
    notes: str = ""

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> "PasswordEntry":
        return cls(
            website=data.get("website", ""),
            username=data.get("username", ""),
            password=data.get("password", ""),
            notes=data.get("notes", ""),
        )

    def matches_search(self, query: str) -> bool:
        query = query.lower()
        return (
            query in self.website.lower()
            or query in self.username.lower()
            or query in self.notes.lower()
        )