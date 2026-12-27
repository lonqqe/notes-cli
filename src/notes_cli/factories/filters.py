"""Фабрики предикатов для фильтрации заметок."""
from datetime import date
from typing import Callable, Iterable, Mapping, Any
Note = Mapping[str, Any]
Predicate = Callable[[Note], bool]

def create_tag_filter(tag: str) -> Predicate:
    wanted = tag.casefold()
    def predicate(note: Note) -> bool:
        return any(str(item).casefold() == wanted for item in note.get("tags", []))
    return predicate

def create_date_filter(after_date: str | date) -> Predicate:
    threshold = date.fromisoformat(after_date) if isinstance(after_date, str) else after_date
    def predicate(note: Note) -> bool:
        try:
            return date.fromisoformat(str(note["created_at"])) >= threshold
        except (KeyError, ValueError, TypeError):
            return False
    return predicate

def create_keyword_search(keyword: str) -> Predicate:
    needle = keyword.casefold()
    def predicate(note: Note) -> bool:
        return needle in str(note.get("title", "")).casefold() or needle in str(note.get("content", "")).casefold()
    return predicate

def create_pipeline(filters: Iterable[Predicate]) -> Callable[[Iterable[Note]], list[Note]]:
    predicates = tuple(filters)
    def pipeline(notes: Iterable[Note]) -> list[Note]:
        return [note for note in notes if all(predicate(note) for predicate in predicates)]
    return pipeline

def create_status_filter(completed: bool) -> Predicate:
    """Создаёт фильтр заметок по статусу выполнения."""
    def predicate(note: Note) -> bool:
        return bool(note.get("completed", False)) is completed
    return predicate
