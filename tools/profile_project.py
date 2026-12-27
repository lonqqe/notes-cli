"""Небольшой воспроизводимый замер фабрик через timeit."""
from timeit import timeit
from notes_cli.factories import create_tag_filter, create_keyword_search

def main():
    notes = [{"title": f"Заметка {i}", "content": "python пример", "tags": ["python" if i % 2 else "учёба"], "created_at": "2026-11-01"} for i in range(1000)]
    for name, predicate in (("tag", create_tag_filter("python")), ("keyword", create_keyword_search("пример"))):
        elapsed = timeit(lambda: [note for note in notes if predicate(note)], number=1000)
        print(f"{name}: {elapsed:.6f} sec / 1000 runs")

if __name__ == "__main__": main()
