# folderreport documentation

`folderreport` is a small Python package that returns a text hierarchy of a
folder and everything inside it. The report shows the absolute path, the
number of files, their combined size, the largest file, and the folder
structure.

## Install

From the project directory, install the package with:

```bash
python -m pip install .
```

If your terminal uses `python3` instead of `python`, use `python3` in the
commands in this guide.

The package requires Python 3.9 or newer and has no third-party runtime
dependencies.

## Use `scan()`

```python
from folderreport import scan

report = scan(r"C:\Users\YourName\Documents")
print(report)
```

Replace the example with the folder you want to scan. `scan()` also accepts a
`Path` object or a path using `~`, such as `"~/Documents"` on macOS or Linux.
The report shows the resolved absolute path, so you can see exactly which
folder was scanned. To scan the entire `C:\` drive, pass `"C:/"`; scanning a
whole drive can take a long time and produce a very large report.

### Function reference

```python
scan(path: Union[str, Path]) -> str
```

`path` is the folder to scan. The function returns a string containing the
absolute folder path, total file count, total file size, largest file, and a
recursively listed tree. The count and size include files inside subfolders
but do not count folders. The largest file is shown as a relative path and
formatted size. Sizes below 1024 bytes are shown in bytes; larger sizes use
KB, MB, GB, or TB, with one decimal place. These units use 1024-byte steps.
Subfolders are indented, folder names end with `/`, and files are listed by
name. Items are sorted alphabetically without regard to letter case.

The function raises:

- `FileNotFoundError` if the path does not exist.
- `NotADirectoryError` if the path points to a file instead of a folder.

An empty folder is shown as `(empty)` and has no largest file.

## Example output

```text
Folder: C:\Users\YourName\Documents
Total files: 2
Total size: 1.2 KB
Largest file: Notes/meeting.txt (1.0 KB)

Folder structure:
  Notes/
    meeting.txt
  todo.txt
```

## Project files

```text
src/folderreport/__init__.py  Scanner implementation
tests/test_scan.py            Scanner tests
readme.md                     Getting started guide
documentation.md              This reference
```

After installing the package as described above, run the tests from the project
directory with:

```bash
python -m unittest discover -s tests
```
