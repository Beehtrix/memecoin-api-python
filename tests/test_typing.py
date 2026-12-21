import ast
import pathlib
import unittest

class TestTypingAssets(unittest.TestCase):
    def test_py_typed_and_stub_valid(self):
        pkg_dir = pathlib.Path(__file__).resolve().parent.parent / "memecoin_api"
        self.assertTrue((pkg_dir / "py.typed").is_file())
        stub = pkg_dir / "__init__.pyi"
        self.assertTrue(stub.is_file())
        ast.parse(stub.read_text(encoding="utf-8"))

if __name__ == "__main__":
    unittest.main()
