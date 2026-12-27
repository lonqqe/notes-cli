from notes_cli.factories import create_tag_filter, create_date_filter, create_keyword_search, create_pipeline, create_status_filter
NOTE = {"title":"Python заметки", "content":"Изучаем замыкания", "tags":["python", "учёба"], "created_at":"2026-11-12"}

def test_tag_match(): assert create_tag_filter("python")(NOTE)
def test_tag_case_insensitive(): assert create_tag_filter("PYTHON")(NOTE)
def test_tag_miss(): assert not create_tag_filter("работа")(NOTE)
def test_date_inclusive(): assert create_date_filter("2026-11-12")(NOTE)
def test_date_after(): assert not create_date_filter("2026-11-13")(NOTE)
def test_date_invalid_note(): assert not create_date_filter("2026-01-01")({"tags":[]})
def test_keyword_title(): assert create_keyword_search("заметки")(NOTE)
def test_keyword_content(): assert create_keyword_search("ЗАМЫКАНИЯ")(NOTE)
def test_keyword_miss(): assert not create_keyword_search("отсутствует")(NOTE)
def test_pipeline_all(): assert create_pipeline([create_tag_filter("python"), create_keyword_search("замыкания")])([NOTE]) == [NOTE]
def test_pipeline_empty(): assert create_pipeline([])([NOTE]) == [NOTE]
def test_pipeline_rejects(): assert create_pipeline([create_tag_filter("x")])([NOTE]) == []
def test_status_filter_completed():
    note = {"completed": True}
    assert create_status_filter(True)(note)

def test_status_filter_active():
    note = {"completed": False}
    assert create_status_filter(False)(note)
