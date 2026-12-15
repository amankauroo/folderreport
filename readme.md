# folderreport

Print a readable folder hierarchy, with file totals and the largest file.

## Requirements

Python 3.9 or newer.

## Install

```bash
python -m pip install folderreport
```

If your terminal uses `python3` instead of `python`, replace `python` with
`python3` in the command.

## Scan a folder

```python
from folderreport import scan

print(scan("~/Documents"))
```

Pass the path to the folder you want to scan. `scan()` accepts a string or a
`pathlib.Path`. It expands `~` and displays the folder's absolute path.

The report counts files and adds their sizes throughout the folder and its
subfolders. It also identifies the largest file. Sizes use bytes for small
values and KB, MB, GB, or TB for larger values. The hierarchy includes every
file and subfolder. Indentation shows which folder contains each item, folder
names end with `/`, and an empty folder is shown as `(empty)`.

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
