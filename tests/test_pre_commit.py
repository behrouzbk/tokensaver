"""The pre-commit hook entry point: `python -m tokensaver.pre_commit FILE...`."""

from pathlib import Path

import pytest

from tokensaver.pre_commit import main

MESSY = (
    "I would like you to please summarize the text below.   \n\n\n\n"
    '{\n    "name": "string",\n    "tags": [\n        "a",\n        "b"\n    ]\n}\n'
)


@pytest.fixture(autouse=True)
def wide_console(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("COLUMNS", "200")


def test_reports_only_the_files_pre_commit_passes(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.chdir(tmp_path)
    (tmp_path / "messy.txt").write_text(MESSY, encoding="utf-8")
    (tmp_path / "lean.md").write_text("Summarize the text.", encoding="utf-8")
    (tmp_path / "not_given.txt").write_text(MESSY, encoding="utf-8")

    assert main(["messy.txt", "lean.md"]) == 0

    out = capsys.readouterr().out
    assert "messy.txt" in out and "lean.md" in out
    assert "not_given.txt" not in out
    assert "Total (2 files)" in out
    assert "Safe fixes" in out and "All fixes" in out


def test_model_option(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.chdir(tmp_path)
    (tmp_path / "messy.txt").write_text(MESSY, encoding="utf-8")

    assert main(["-m", "gemini-2.5-flash", "messy.txt"]) == 0

    out = capsys.readouterr().out
    assert "gemini-2.5-flash" in out and "estimated" in out


def test_no_files_does_nothing(capsys: pytest.CaptureFixture[str]) -> None:
    assert main([]) == 0
    assert capsys.readouterr().out == ""


def test_unknown_model_is_an_error(capsys: pytest.CaptureFixture[str], tmp_path: Path) -> None:
    (tmp_path / "a.txt").write_text("Hello", encoding="utf-8")

    assert main(["-m", "no-such-model", str(tmp_path / "a.txt")]) == 2

    assert "Error" in capsys.readouterr().err


def test_non_utf8_file_is_skipped(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.chdir(tmp_path)
    (tmp_path / "ok.txt").write_text("Hello", encoding="utf-8")
    (tmp_path / "binary.txt").write_bytes(b"\xff\xfe\x00\x81")

    assert main(["ok.txt", "binary.txt"]) == 0

    out = capsys.readouterr().out
    assert "ok.txt" in out
    assert "Skipped (not UTF-8 text): binary.txt" in out
