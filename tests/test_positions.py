import unittest
from positions import select_positions


class PositionTests(unittest.TestCase):
    def test_original_final_token(self):
        self.assertEqual(select_positions(range(3, 11), 14, 1), (14,))

    def test_four_positions(self):
        self.assertEqual(select_positions(range(3, 11), 14, 4), (4, 6, 8, 14))

    def test_nearest_rank_odd_length(self):
        self.assertEqual(select_positions(range(5, 14), 15, 4), (7, 9, 11, 15))

    def test_short_span_deduplication(self):
        self.assertEqual(select_positions([3], 5, 4), (3, 5))
        self.assertEqual(select_positions([3], 3, 4), (3,))

    def test_noncontiguous_logical_indices(self):
        self.assertEqual(select_positions([1, 3, 5, 7], 8, 4), (1, 3, 5, 8))

    def test_invalid_span(self):
        for indices in ([0, -1], [3, 2], [2, 2], [1, 11]):
            with self.subTest(indices=indices), self.assertRaises(ValueError):
                select_positions(indices, 10, 4)

    def test_missing_span(self):
        with self.assertRaises(ValueError):
            select_positions([], 10, 4)

    def test_invalid_count(self):
        with self.assertRaises(ValueError):
            select_positions([1], 2, 2)

    def test_invalid_final_index(self):
        with self.assertRaises(ValueError):
            select_positions([], -1, 1)


if __name__ == "__main__":
    unittest.main()
