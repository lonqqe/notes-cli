import json
from argparse import Namespace
from notes_cli.cli import main, run
from notes_cli.pipeline import NoteProcessor
from notes_cli.factories import create_tag_filter
from tests.test_analyzers import NOTE

def test_processor_sorts_descending():
    older={**NOTE,"created_at":"2026-01-01"}; assert NoteProcessor().process([older, NOTE]) == [NOTE, older]
def test_processor_filters(): assert NoteProcessor([create_tag_filter("python")]).process([NOTE]) == [NOTE]
def test_cli_help():
    try: main(["--help"])
    except SystemExit as exc: assert exc.code == 0
def test_cli_process(tmp_path):
    src=tmp_path/"in.json"; out=tmp_path/"out.json"; src.write_text(json.dumps([NOTE]), encoding="utf-8")
    assert main(["-i",str(src),"-o",str(out),"--mode","process"]) == 0
    assert json.loads(out.read_text(encoding="utf-8")) == [NOTE]
def test_cli_stats(tmp_path, capsys):
    src=tmp_path/"in.json"; src.write_text(json.dumps([NOTE]), encoding="utf-8")
    assert main(["-i",str(src),"--mode","stats"]) == 0
    assert '"total": 1' in capsys.readouterr().out
def test_cli_missing_file(tmp_path): assert main(["-i",str(tmp_path/"none.json")]) == 1
def test_cli_invalid_json(tmp_path):
    src=tmp_path/"bad.json"; src.write_text("{", encoding="utf-8")
    assert main(["-i",str(src)]) == 3
def test_cli_analyze(tmp_path, capsys):
    src=tmp_path/"in.json"; src.write_text(json.dumps([NOTE]), encoding="utf-8")
    assert main(["-i",str(src),"--mode","analyze"]) == 0
    assert '"total": 1' in capsys.readouterr().out
