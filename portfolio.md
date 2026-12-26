# folderreport

## Excerpt

folderreport is a lightweight Python package that scans a directory and returns a readable text report with file totals, folder size, the largest file, and a complete hierarchical folder tree.

## Project Description

folderreport is a small, dependency-free Python utility designed to make folder contents easy to understand at a glance. Given a local directory path, the package returns a structured report showing the resolved absolute folder path, total number of files, combined file size, largest file, and a recursively indented representation of every file and subfolder.

The package accepts both string paths and `pathlib.Path` objects. It expands `~` for the user's home directory and resolves the supplied path to an absolute path before scanning. The report includes nested folders and files, sorted alphabetically without regard to letter case, while keeping folder names identifiable with `/` suffixes and empty directories visible as `(empty)`.

Folder totals are calculated recursively across all subfolders. The largest file is identified by comparing file sizes and is reported by a relative path with a human-readable size. Sizes below 1024 bytes are shown in bytes; larger values are converted to KB, MB, GB, or TB using 1024-byte increments and one decimal place.

The public API is intentionally simple:

```python
from pathlib import Path
from folderreport import scan

report = scan("~/Documents")
print(report)

# A pathlib.Path is also supported.
print(scan(Path("/Users/YourName/Downloads")))
```

## Example Report

```text
Folder: /Users/YourName/Documents
Total files: 2
Total size: 1.2 KB
Largest file: Notes/meeting.txt (1.0 KB)

Folder structure:
  Notes/
    meeting.txt
  todo.txt
```

## Key Features

- Recursively scans a folder and every subfolder
- Counts all files within the folder hierarchy
- Calculates the combined size of all files
- Identifies the largest file and shows it with a relative path
- Formats byte values as bytes, KB, MB, GB, or TB
- Produces an indented, alphabetically sorted folder tree
- Shows empty folders and marks completely empty directories
- Supports `str` and `pathlib.Path` inputs
- Expands `~` and returns a resolved absolute folder path
- Raises clear exceptions for missing paths and file inputs
- Requires no third-party runtime dependencies

## Installation

```bash
python -m pip install folderreport
```

The project requires Python 3.9 or newer. For terminals using `python3`, run:

```bash
python3 -m pip install folderreport
```

It can also be installed from a local checkout:

```bash
python -m pip install .
```

## API and Error Handling

```python
scan(path: str | pathlib.Path) -> str
```

`scan()` returns a complete text report as a string.

- `FileNotFoundError` is raised when the supplied path does not exist.
- `NotADirectoryError` is raised when the supplied path points to a file.
- Empty folders report zero files, a total size of `0 bytes`, `(none)` as the largest file, and `(empty)` in the folder structure.

## Technology Stack

- Python 3.9+
- `pathlib` for cross-platform path handling
- `typing` for public API input typing
- `setuptools` for package building
- Python's standard `unittest` framework for tests
- PyPI-compatible Python packaging

## Implementation Overview

The core implementation is contained in `src/folderreport/__init__.py`. `_format_size()` converts raw byte counts into readable units, while `scan()` resolves the target folder, recursively gathers its entries, calculates file totals, identifies the largest file, and constructs the final report.

Entries are sorted by case-insensitive string value. The report is assembled in a deterministic order so the same folder produces the same text structure.

The package follows a src-layout structure:

```text
src/folderreport/__init__.py  Package implementation
tests/test_scan.py            Automated unit tests
readme.md                     Installation and usage guide
documentation.md              Detailed API documentation
pyproject.toml                Package metadata and build configuration
```

## Testing

The test suite uses `unittest` and covers:

- Complete folder hierarchy reporting
- Recursive file totals
- Empty folders
- Largest-file identification
- KB and GB size formatting
- Rejection of file paths passed where a folder is expected

Run the tests from the project directory with:

```bash
python -m unittest discover -s tests
```

## Package Information

- Package name: `folderreport`
- Current project version: `0.1.2`
- License: MIT
- Repository: [amankauroo/folderreport](https://github.com/amankauroo/folderreport)
- Primary use: Local folder analysis, filesystem reporting, and embedding into Python tools or scripts

## My Role

I planned and developed folderreport as a practical Python package, implemented its recursive filesystem scanning and report formatting, designed the public `scan()` API, created usage and API documentation, configured package metadata and installation, and added unit tests for output formatting, empty directories, error handling, and size conversion.
