"""Последовательная обработка и сохранение заметок."""
from ..factories import create_pipeline
class NoteProcessor:
    def __init__(self, filters=()): self.filters = tuple(filters)
    def process(self, notes):
        result = create_pipeline(self.filters)(notes)
        return sorted(result, key=lambda item: item["created_at"], reverse=True)
