# tools/file_tools.py

import os
from pathlib import Path


def list_files(path: str = ".") -> str:
    """
    List files and directories in the given path.
    Returns a human-readable string.
    """
    p = Path(path).expanduser()
    if not p.exists():
        return f"[file_tools] Path does not exist: {p}"

    entries = []
    for item in p.iterdir():
        kind = "DIR " if item.is_dir() else "FILE"
        entries.append(f"{kind}  {item.name}")

    if not entries:
        return f"[file_tools] Path is empty: {p}"

    return f"[file_tools] Listing for {p}:\n" + "\n".join(entries)


def read_text_file(path: str) -> str:
    """
    Read a text file and return its contents (truncated if too long).
    """
    p = Path(path).expanduser()
    if not p.exists():
        return f"[file_tools] File does not exist: {p}"
    if not p.is_file():
        return f"[file_tools] Not a file: {p}"

    try:
        text = p.read_text(encoding="utf-8", errors="replace")
    except Exception as e:
        return f"[file_tools] Error reading file {p}: {e}"

    if len(text) > 4000:
        return f"[file_tools] Contents of {p} (truncated):\n" + text[:4000] + "\n...[truncated]..."
    else:
        return f"[file_tools] Contents of {p}:\n" + text
