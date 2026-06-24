"""File handling utility module."""

import json
import os
from pathlib import Path
from typing import Any, Dict, List, Optional, Union


class FileHandler:
    """Provides file system operations and utilities."""

    @staticmethod
    def read_text(filepath: Union[str, Path]) -> str:
        """Read entire text file contents.

        Raises:
            FileNotFoundError: If the file does not exist.
        """
        path = Path(filepath)
        if not path.exists():
            raise FileNotFoundError(f"File not found: {filepath}")
        return path.read_text(encoding="utf-8")

    @staticmethod
    def write_text(filepath: Union[str, Path], content: str) -> None:
        """Write text content to a file, creating parent directories if needed."""
        path = Path(filepath)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    @staticmethod
    def append_text(filepath: Union[str, Path], content: str) -> None:
        """Append text content to a file, creating it if it doesn't exist."""
        path = Path(filepath)
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "a", encoding="utf-8") as f:
            f.write(content)

    @staticmethod
    def read_json(filepath: Union[str, Path]) -> Any:
        """Read and parse a JSON file.

        Raises:
            FileNotFoundError: If the file does not exist.
            json.JSONDecodeError: If the file contains invalid JSON.
        """
        content = FileHandler.read_text(filepath)
        return json.loads(content)

    @staticmethod
    def write_json(
        filepath: Union[str, Path], data: Any, pretty: bool = True
    ) -> None:
        """Write data to a JSON file."""
        content = json.dumps(data, indent=2 if pretty else None, sort_keys=True)
        FileHandler.write_text(filepath, content)

    @staticmethod
    def read_lines(filepath: Union[str, Path]) -> List[str]:
        """Read a text file into a list of lines (stripped of trailing newlines).

        Raises:
            FileNotFoundError: If the file does not exist.
        """
        content = FileHandler.read_text(filepath)
        return content.splitlines()

    @staticmethod
    def write_lines(filepath: Union[str, Path], lines: List[str]) -> None:
        """Write a list of strings as lines to a file."""
        content = "\n".join(lines) + "\n"
        FileHandler.write_text(filepath, content)

    @staticmethod
    def file_exists(filepath: Union[str, Path]) -> bool:
        """Check if a file exists."""
        return Path(filepath).is_file()

    @staticmethod
    def dir_exists(dirpath: Union[str, Path]) -> bool:
        """Check if a directory exists."""
        return Path(dirpath).is_dir()

    @staticmethod
    def list_files(
        dirpath: Union[str, Path],
        pattern: str = "*",
        recursive: bool = False,
    ) -> List[str]:
        """List files matching a pattern in a directory.

        Raises:
            FileNotFoundError: If the directory does not exist.
        """
        path = Path(dirpath)
        if not path.is_dir():
            raise FileNotFoundError(f"Directory not found: {dirpath}")
        if recursive:
            return [str(f) for f in path.rglob(pattern) if f.is_file()]
        return [str(f) for f in path.glob(pattern) if f.is_file()]

    @staticmethod
    def get_file_size(filepath: Union[str, Path]) -> int:
        """Get the size of a file in bytes.

        Raises:
            FileNotFoundError: If the file does not exist.
        """
        path = Path(filepath)
        if not path.exists():
            raise FileNotFoundError(f"File not found: {filepath}")
        return path.stat().st_size

    @staticmethod
    def get_extension(filepath: Union[str, Path]) -> str:
        """Get the file extension (including the dot)."""
        return Path(filepath).suffix

    @staticmethod
    def change_extension(filepath: Union[str, Path], new_ext: str) -> str:
        """Return the filepath with a new extension.

        Args:
            filepath: Original file path.
            new_ext: New extension (with or without leading dot).
        """
        path = Path(filepath)
        if not new_ext.startswith("."):
            new_ext = "." + new_ext
        return str(path.with_suffix(new_ext))

    @staticmethod
    def ensure_dir(dirpath: Union[str, Path]) -> None:
        """Create a directory and all parent directories if they don't exist."""
        Path(dirpath).mkdir(parents=True, exist_ok=True)

    @staticmethod
    def delete_file(filepath: Union[str, Path]) -> bool:
        """Delete a file if it exists. Returns True if deleted, False if not found."""
        path = Path(filepath)
        if path.is_file():
            path.unlink()
            return True
        return False

    @staticmethod
    def copy_file(src: Union[str, Path], dst: Union[str, Path]) -> None:
        """Copy a file from src to dst, creating parent directories if needed.

        Raises:
            FileNotFoundError: If the source file does not exist.
        """
        import shutil

        src_path = Path(src)
        if not src_path.is_file():
            raise FileNotFoundError(f"Source file not found: {src}")
        dst_path = Path(dst)
        dst_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(str(src_path), str(dst_path))

    @staticmethod
    def safe_filename(filename: str) -> str:
        """Sanitize a filename by removing or replacing unsafe characters."""
        filename = filename.strip()
        filename = filename.replace(" ", "_")
        import re

        filename = re.sub(r"[^\w.\-]", "", filename)
        return filename or "unnamed"
