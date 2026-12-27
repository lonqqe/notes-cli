"""Контейнер заметок и методы анализа."""
import json
from collections import Counter
from pathlib import Path
from typing import Iterable, Mapping, Any

class NoteBook:
    def __init__(self, notes: Iterable[Mapping[str, Any]] = ()):
        self.notes = [self._validate(note) for note in notes]

    @staticmethod
    def _validate(note):
        required = {"title", "content", "tags", "created_at"}
        if not isinstance(note, Mapping) or not required.issubset(note):
            raise ValueError("Заметка должна содержать title, content, tags и created_at")
        if not isinstance(note["title"], str) or not isinstance(note["content"], str) or not isinstance(note["tags"], list):
            raise ValueError("Некорректные типы полей заметки")
        from datetime import date
        date.fromisoformat(str(note["created_at"]))
        return {"title": note["title"], "content": note["content"], "tags": list(note["tags"]), "created_at": str(note["created_at"])}

    @classmethod
    def from_json(cls, path):
        with Path(path).open(encoding="utf-8") as stream:
            data = json.load(stream)
        if not isinstance(data, list):
            raise ValueError("Корень JSON должен быть списком")
        return cls(data)

    @classmethod
    def from_notes_list(cls, notes):
        return cls(notes)

    def to_json(self, path):
        target = Path(path)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(self.notes, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    def __len__(self): return len(self.notes)
    def __str__(self): return f"NoteBook({len(self)} заметок)"
    def __iter__(self): return iter(self.notes)
    def __call__(self): return list(self.notes)

    def analyze(self):
        titles = [n["title"].casefold() for n in self.notes]
        tags = Counter(tag for n in self.notes for tag in n["tags"])
        return {"total": len(self), "duplicate_titles": sorted(t for t, count in Counter(titles).items() if count > 1), "tags": dict(tags)}

    def stats(self):
        tags = Counter(tag for n in self.notes for tag in n["tags"])
        months = Counter(n["created_at"][:7] for n in self.notes)
        return {"total": len(self), "tags": dict(tags), "months": dict(sorted(months.items()))}
    def search(self, query: str):
        """Ищет заметки по заголовку или содержимому без учёта регистра."""
        needle = query.casefold()
        return [
            note for note in self.notes
            if needle in note["title"].casefold()
            or needle in note["content"].casefold()
        ]
