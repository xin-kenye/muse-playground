import random
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from fable_picker import FABLES, load_last_title, pick_fable, save_last_title


class PickFableTest(unittest.TestCase):
    def test_avoids_last_title(self):
        for seed in range(50):
            picked = pick_fable(FABLES, "塞翁失马", rng=random.Random(seed))
            self.assertNotEqual(picked.title, "塞翁失马")

    def test_min_difficulty(self):
        for seed in range(50):
            picked = pick_fable(FABLES, min_difficulty=3, rng=random.Random(seed))
            self.assertGreaterEqual(picked.difficulty, 3)

    def test_history_round_trip(self):
        import tempfile

        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "history.json"
            self.assertIsNone(load_last_title(path))
            save_last_title("庄周梦蝶", path)
            self.assertEqual(load_last_title(path), "庄周梦蝶")


if __name__ == "__main__":
    unittest.main()
