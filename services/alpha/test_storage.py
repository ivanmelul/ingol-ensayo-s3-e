import os
import tempfile
import unittest

import storage


class StorageTest(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.dir.name, "tareas.json")

    def tearDown(self):
        self.dir.cleanup()

    def test_add_then_load(self):
        self.assertEqual(storage.add(self.path, "comprar pan"), 1)
        self.assertEqual(storage.load(self.path)["tasks"], [{"id": 1, "text": "comprar pan", "done": False}])

    def test_complete_marks_done(self):
        storage.add(self.path, "comprar pan")
        storage.complete(self.path, 1)
        self.assertTrue(storage.load(self.path)["tasks"][0]["done"])

    def test_complete_missing_leaves_file_unchanged(self):
        storage.add(self.path, "comprar pan")
        before = open(self.path, encoding="utf-8").read()
        with self.assertRaises(KeyError):
            storage.complete(self.path, 99)
        self.assertEqual(open(self.path, encoding="utf-8").read(), before)

    def test_empty_text_rejected_and_nothing_saved(self):
        with self.assertRaises(ValueError):
            storage.add(self.path, "  ")
        self.assertFalse(os.path.exists(self.path))

    def test_ids_are_never_reused(self):
        storage.add(self.path, "a")
        storage.add(self.path, "b")
        self.assertEqual(storage.add(self.path, "c"), 3)


if __name__ == "__main__":
    unittest.main()
