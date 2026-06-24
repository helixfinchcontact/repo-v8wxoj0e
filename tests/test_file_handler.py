"""Comprehensive tests for file_handler module (42% -> target 100%)."""

import json
import os
import tempfile
from pathlib import Path

import pytest
from src.utils.file_handler import FileHandler


@pytest.fixture
def tmp_dir():
    """Create a temporary directory for test files."""
    with tempfile.TemporaryDirectory() as d:
        yield Path(d)


@pytest.fixture
def sample_file(tmp_dir):
    """Create a sample text file."""
    fp = tmp_dir / "sample.txt"
    fp.write_text("hello\nworld\n", encoding="utf-8")
    return fp


class TestReadText:
    def test_reads_content(self, sample_file):
        assert FileHandler.read_text(sample_file) == "hello\nworld\n"

    def test_file_not_found(self, tmp_dir):
        with pytest.raises(FileNotFoundError):
            FileHandler.read_text(tmp_dir / "nonexistent.txt")

    def test_accepts_string_path(self, sample_file):
        result = FileHandler.read_text(str(sample_file))
        assert "hello" in result


class TestWriteText:
    def test_creates_file(self, tmp_dir):
        fp = tmp_dir / "new.txt"
        FileHandler.write_text(fp, "content")
        assert fp.read_text(encoding="utf-8") == "content"

    def test_creates_parent_dirs(self, tmp_dir):
        fp = tmp_dir / "sub" / "dir" / "file.txt"
        FileHandler.write_text(fp, "nested")
        assert fp.read_text(encoding="utf-8") == "nested"

    def test_overwrites_existing(self, sample_file):
        FileHandler.write_text(sample_file, "new content")
        assert FileHandler.read_text(sample_file) == "new content"


class TestAppendText:
    def test_appends_to_existing(self, sample_file):
        FileHandler.append_text(sample_file, "appended")
        content = FileHandler.read_text(sample_file)
        assert content.endswith("appended")

    def test_creates_new_file(self, tmp_dir):
        fp = tmp_dir / "append_new.txt"
        FileHandler.append_text(fp, "first")
        assert FileHandler.read_text(fp) == "first"


class TestReadJson:
    def test_reads_json(self, tmp_dir):
        fp = tmp_dir / "data.json"
        fp.write_text('{"key": "value"}', encoding="utf-8")
        result = FileHandler.read_json(fp)
        assert result == {"key": "value"}

    def test_invalid_json(self, tmp_dir):
        fp = tmp_dir / "bad.json"
        fp.write_text("{invalid}", encoding="utf-8")
        with pytest.raises(json.JSONDecodeError):
            FileHandler.read_json(fp)

    def test_file_not_found(self, tmp_dir):
        with pytest.raises(FileNotFoundError):
            FileHandler.read_json(tmp_dir / "missing.json")


class TestWriteJson:
    def test_writes_json(self, tmp_dir):
        fp = tmp_dir / "out.json"
        FileHandler.write_json(fp, {"a": 1, "b": 2})
        result = FileHandler.read_json(fp)
        assert result == {"a": 1, "b": 2}

    def test_compact_json(self, tmp_dir):
        fp = tmp_dir / "compact.json"
        FileHandler.write_json(fp, {"a": 1}, pretty=False)
        content = FileHandler.read_text(fp)
        assert "\n" not in content.strip()

    def test_pretty_json(self, tmp_dir):
        fp = tmp_dir / "pretty.json"
        FileHandler.write_json(fp, {"a": 1}, pretty=True)
        content = FileHandler.read_text(fp)
        assert "\n" in content


class TestReadLines:
    def test_reads_lines(self, sample_file):
        lines = FileHandler.read_lines(sample_file)
        assert lines == ["hello", "world"]

    def test_file_not_found(self, tmp_dir):
        with pytest.raises(FileNotFoundError):
            FileHandler.read_lines(tmp_dir / "missing.txt")


class TestWriteLines:
    def test_writes_lines(self, tmp_dir):
        fp = tmp_dir / "lines.txt"
        FileHandler.write_lines(fp, ["line1", "line2", "line3"])
        lines = FileHandler.read_lines(fp)
        assert lines == ["line1", "line2", "line3"]


class TestFileExists:
    def test_existing_file(self, sample_file):
        assert FileHandler.file_exists(sample_file) is True

    def test_nonexistent_file(self, tmp_dir):
        assert FileHandler.file_exists(tmp_dir / "nope.txt") is False

    def test_directory_is_not_file(self, tmp_dir):
        assert FileHandler.file_exists(tmp_dir) is False


class TestDirExists:
    def test_existing_dir(self, tmp_dir):
        assert FileHandler.dir_exists(tmp_dir) is True

    def test_nonexistent_dir(self, tmp_dir):
        assert FileHandler.dir_exists(tmp_dir / "nope") is False

    def test_file_is_not_dir(self, sample_file):
        assert FileHandler.dir_exists(sample_file) is False


class TestListFiles:
    def test_lists_files(self, tmp_dir):
        (tmp_dir / "a.txt").write_text("a", encoding="utf-8")
        (tmp_dir / "b.txt").write_text("b", encoding="utf-8")
        files = FileHandler.list_files(tmp_dir)
        assert len(files) == 2

    def test_pattern_filter(self, tmp_dir):
        (tmp_dir / "a.txt").write_text("a", encoding="utf-8")
        (tmp_dir / "b.py").write_text("b", encoding="utf-8")
        files = FileHandler.list_files(tmp_dir, pattern="*.txt")
        assert len(files) == 1

    def test_recursive(self, tmp_dir):
        sub = tmp_dir / "sub"
        sub.mkdir()
        (tmp_dir / "top.txt").write_text("top", encoding="utf-8")
        (sub / "bottom.txt").write_text("bottom", encoding="utf-8")
        files = FileHandler.list_files(tmp_dir, pattern="*.txt", recursive=True)
        assert len(files) == 2

    def test_nonrecursive_excludes_subdirs(self, tmp_dir):
        sub = tmp_dir / "sub"
        sub.mkdir()
        (tmp_dir / "top.txt").write_text("top", encoding="utf-8")
        (sub / "bottom.txt").write_text("bottom", encoding="utf-8")
        files = FileHandler.list_files(tmp_dir, pattern="*.txt", recursive=False)
        assert len(files) == 1

    def test_nonexistent_dir(self, tmp_dir):
        with pytest.raises(FileNotFoundError):
            FileHandler.list_files(tmp_dir / "nope")


class TestGetFileSize:
    def test_basic(self, sample_file):
        size = FileHandler.get_file_size(sample_file)
        assert size > 0

    def test_empty_file(self, tmp_dir):
        fp = tmp_dir / "empty.txt"
        fp.write_text("", encoding="utf-8")
        assert FileHandler.get_file_size(fp) == 0

    def test_not_found(self, tmp_dir):
        with pytest.raises(FileNotFoundError):
            FileHandler.get_file_size(tmp_dir / "missing.txt")


class TestGetExtension:
    def test_basic(self):
        assert FileHandler.get_extension("file.txt") == ".txt"

    def test_no_extension(self):
        assert FileHandler.get_extension("Makefile") == ""

    def test_multiple_dots(self):
        assert FileHandler.get_extension("archive.tar.gz") == ".gz"


class TestChangeExtension:
    def test_basic(self):
        result = FileHandler.change_extension("file.txt", ".md")
        assert result == "file.md"

    def test_without_leading_dot(self):
        result = FileHandler.change_extension("file.txt", "md")
        assert result == "file.md"

    def test_no_existing_extension(self):
        result = FileHandler.change_extension("Makefile", ".bak")
        assert result == "Makefile.bak"


class TestEnsureDir:
    def test_creates_directory(self, tmp_dir):
        new_dir = tmp_dir / "new" / "nested"
        FileHandler.ensure_dir(new_dir)
        assert new_dir.is_dir()

    def test_existing_directory(self, tmp_dir):
        FileHandler.ensure_dir(tmp_dir)
        assert tmp_dir.is_dir()


class TestDeleteFile:
    def test_deletes_existing(self, sample_file):
        assert FileHandler.delete_file(sample_file) is True
        assert not sample_file.exists()

    def test_nonexistent_returns_false(self, tmp_dir):
        assert FileHandler.delete_file(tmp_dir / "nope.txt") is False


class TestCopyFile:
    def test_basic_copy(self, sample_file, tmp_dir):
        dst = tmp_dir / "copy.txt"
        FileHandler.copy_file(sample_file, dst)
        assert dst.read_text(encoding="utf-8") == sample_file.read_text(encoding="utf-8")

    def test_creates_parent_dirs(self, sample_file, tmp_dir):
        dst = tmp_dir / "sub" / "copy.txt"
        FileHandler.copy_file(sample_file, dst)
        assert dst.exists()

    def test_source_not_found(self, tmp_dir):
        with pytest.raises(FileNotFoundError):
            FileHandler.copy_file(tmp_dir / "nope.txt", tmp_dir / "dst.txt")


class TestSafeFilename:
    def test_spaces_replaced(self):
        assert FileHandler.safe_filename("my file.txt") == "my_file.txt"

    def test_special_chars_removed(self):
        result = FileHandler.safe_filename("file@#$.txt")
        assert result == "file.txt"

    def test_preserves_valid_chars(self):
        assert FileHandler.safe_filename("valid-name_123.txt") == "valid-name_123.txt"

    def test_empty_returns_unnamed(self):
        assert FileHandler.safe_filename("@#$") == "unnamed"

    def test_strips_whitespace(self):
        assert FileHandler.safe_filename("  file.txt  ") == "file.txt"
