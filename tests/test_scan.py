import tempfile
import unittest
from pathlib import Path

from folderreport import _format_size, scan


class ScanTests(unittest.TestCase):
    def test_report_lists_totals_and_complete_tree(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            nested = root / "nested"
            nested.mkdir()
            (root / "empty").mkdir()
            (root / "small.txt").write_text("small", encoding="utf-8")
            (nested / "first.txt").write_text("same content", encoding="utf-8")
            (nested / "second.txt").write_text("same content", encoding="utf-8")

            report = scan(root)

            self.assertEqual(
                report,
                f"Folder: {root.resolve()}\n"
                "Total files: 3\n"
                "Total size: 29 bytes\n"
                "Largest file: nested/first.txt (12 bytes)\n\n"
                "Folder structure:\n"
                "  empty/\n"
                "  nested/\n"
                "    first.txt\n"
                "    second.txt\n"
                "  small.txt",
            )

    def test_report_for_empty_folder(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            report = scan(temporary_directory)

        self.assertEqual(
            report,
            f"Folder: {Path(temporary_directory).resolve()}\n"
            "Total files: 0\n"
            "Total size: 0 bytes\n"
            "Largest file: (none)\n\n"
            "Folder structure:\n"
            "  (empty)",
        )

    def test_report_formats_file_sizes_in_kilobytes(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            (root / "large.txt").write_bytes(b"x" * 2048)

            report = scan(root)

        self.assertIn("Total files: 1", report)
        self.assertIn("Total size: 2.0 KB", report)
        self.assertIn("Largest file: large.txt (2.0 KB)", report)

    def test_size_formatter_shows_gigabytes(self):
        self.assertEqual(_format_size(1024**3), "1.0 GB")

    def test_non_folder_path_raises(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            file_path = Path(temporary_directory) / "file.txt"
            file_path.touch()

            with self.assertRaises(NotADirectoryError):
                scan(file_path)


if __name__ == "__main__":
    unittest.main()
