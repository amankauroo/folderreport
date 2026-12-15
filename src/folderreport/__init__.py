from pathlib import Path
from typing import Union


def _format_size(size_in_bytes: int) -> str:
    """Turn a byte count into a short, readable size."""
    size = float(size_in_bytes)
    unit = "bytes"

    for next_unit in ("KB", "MB", "GB", "TB"):
        if size < 1024:
            break
        size /= 1024
        unit = next_unit

    if unit == "bytes":
        return f"{size_in_bytes} bytes"
    return f"{size:.1f} {unit}"


def scan(path: Union[str, Path]) -> str:
    """Return the folder path, file totals, and complete folder tree."""
    folder = Path(path).expanduser().resolve()
    if not folder.exists():
        raise FileNotFoundError(f"Folder does not exist: {folder}")
    if not folder.is_dir():
        raise NotADirectoryError(f"Not a folder: {folder}")

    entries = sorted(folder.rglob("*"), key=lambda item: str(item).lower())

    file_count = 0
    total_size = 0
    largest_file = None
    largest_size = -1
    for item in entries:
        if item.is_file():
            size = item.stat().st_size
            file_count += 1
            total_size += size
            if size > largest_size:
                largest_file = item
                largest_size = size

    lines = [
        f"Folder: {folder}",
        f"Total files: {file_count}",
        f"Total size: {_format_size(total_size)}",
    ]
    if largest_file is None:
        lines.append("Largest file: (none)")
    else:
        relative_path = largest_file.relative_to(folder).as_posix()
        lines.append(
            f"Largest file: {relative_path} ({_format_size(largest_size)})"
        )

    lines.extend(["", "Folder structure:"])
    if not entries:
        lines.append("  (empty)")

    for item in entries:
        relative_path = item.relative_to(folder)
        indent = "  " * (len(relative_path.parts) - 1)
        name = relative_path.name
        if item.is_dir():
            name += "/"
        lines.append(f"  {indent}{name}")

    return "\n".join(lines)
