import json
import pytest
from notes_cli.analyzers import NoteBook
NOTE = {"title":"Заметка", "content":"Текст", "tags":["python"], "created_at":"2026-11-12"}

def test_from_list(): assert len(NoteBook.from_notes_list([NOTE])) == 1
def test_from_json(tmp_path):
    path = tmp_path / "notes.json"; path.write_text(json.dumps([NOTE]), encoding="utf-8")
    assert len(NoteBook.from_json(path)) == 1
def test_to_json(tmp_path):
    path = tmp_path / "nested" / "out.json"; NoteBook([NOTE]).to_json(path)
    assert json.loads(path.read_text(encoding="utf-8")) == [NOTE]
def test_len_str_iter_call():
    book = NoteBook([NOTE]); assert len(book) == 1; assert "1" in str(book); assert list(book) == [NOTE]; assert book() == [NOTE]
def test_invalid_fields():
    with pytest.raises(ValueError): NoteBook([{"title":"bad"}])
def test_invalid_date():
    with pytest.raises(ValueError): NoteBook([{**NOTE, "created_at":"yesterday"}])
def test_json_root_must_be_list(tmp_path):
    path=tmp_path/"bad.json"; path.write_text("{}", encoding="utf-8")
    with pytest.raises(ValueError): NoteBook.from_json(path)
def test_analyze_duplicates_and_tags():
    book=NoteBook([NOTE, {**NOTE, "title":"ЗАМЕТКА", "tags":["python", "study"]}])
    result=book.analyze(); assert result["total"] == 2; assert result["duplicate_titles"] == ["заметка"]; assert result["tags"]["python"] == 2
def test_stats_months():
    result=NoteBook([NOTE]).stats(); assert result["months"] == {"2026-11":1}; assert result["total"] == 1
def test_search_by_title():
    assert NoteBook([NOTE]).search("ЗАМЕТКА") == [NOTE]

def test_search_by_content():
    assert NoteBook([NOTE]).search("тЕКСТ") == [NOTE]

def test_search_no_match():
    assert NoteBook([NOTE]).search("отсутствует") == []
