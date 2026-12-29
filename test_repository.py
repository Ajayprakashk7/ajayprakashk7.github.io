from pathlib import Path
from subprocess import check_output
import unittest


class SourceTree(unittest.TestCase):
    def test_source_tree(self):
        paths = check_output(["git","ls-files","-z"]).decode().split("\0")
        for path in paths:
            self.assertNotIn(path.split("/")[0], (".env","env.local","node_modules",".next",".DS_Store"))
        self.assertIn("Ajayprakashk7/sign-language-translation",Path("index.html").read_text())
