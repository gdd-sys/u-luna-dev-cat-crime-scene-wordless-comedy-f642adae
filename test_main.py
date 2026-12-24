"""Unit tests for the entry gate checks in main.py."""
import os
import struct
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import main


class CheckTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(os.path.join(main.HERE, "entry.png"), "rb") as f:
            cls.good = f.read()

    def test_valid_entry(self):
        width, height, count = main.check(self.good)
        self.assertEqual((width, height), (1024, 1024))
        self.assertLessEqual(count, main.MAX_BYTES)
        self.assertEqual(count, len(self.good))

    def test_negative_cases(self):
        # Raises SystemExit if any corrupted variant passes check().
        main.negative_cases(self.good)

    def test_rejects_empty(self):
        with self.assertRaises(AssertionError):
            main.check(b"")

    def test_rejects_wrong_dimensions(self):
        bad = self.good[:16] + struct.pack(">II", 512, 512) + self.good[24:]
        with self.assertRaises(AssertionError):
            main.check(bad)

    def test_rejects_truncated(self):
        with self.assertRaises(AssertionError):
            main.check(self.good[:-12])

    def test_pinned_digest_and_signature(self):
        import hashlib

        self.assertEqual(
            hashlib.sha256(self.good).hexdigest(), main.PINNED_SHA256
        )
        self.assertEqual(self.good[:8], main.PNG_MAGIC)
        self.assertEqual(len(self.good), 531797)
        flipped = self.good[:200] + bytes([self.good[200] ^ 0x01]) + self.good[201:]
        with self.assertRaises(AssertionError):
            main.check(flipped)

    def test_rejects_oversized(self):
        with self.assertRaises(AssertionError):
            main.check(self.good + b"\x00" * main.MAX_BYTES)


if __name__ == "__main__":
    unittest.main()
