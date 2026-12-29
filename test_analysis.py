"""Fictional wording examples and consistency checks for the aggregate counts."""

import unittest

from analysis import GRADES, compare_words, load_counts, recover, results, words


class WordingTests(unittest.TestCase):
    def test_normalisation(self):
        self.assertEqual(compare_words(words("Ёж, ещё!"), words("еж еще")), "preserved")

    def test_order_and_repetition(self):
        ref = words("red red kite")
        self.assertEqual(compare_words(ref, words("red kite")), "less_specific")
        self.assertEqual(compare_words(ref, words("kite red")), "changed")
        self.assertEqual(compare_words(ref, words("red red red")), "changed")

    def test_missing_words_and_unmatched_copy(self):
        self.assertEqual(compare_words(["kite"], []), "unlocated")
        self.assertIsNone(recover([None, None]))
        self.assertEqual(recover([None, "unlocated"]), "unlocated")
        with self.assertRaises(ValueError):
            compare_words([], ["kite"])

    def test_copies_cannot_be_spliced(self):
        ref = words("a blue umbrella")
        grades = [compare_words(ref, words(s)) for s in ("a blue", "umbrella")]
        self.assertEqual(recover(grades), "less_specific")
        self.assertEqual(recover(["uncertain", "preserved"]), "preserved")


class CountTests(unittest.TestCase):
    def test_coverage(self):
        data = load_counts()
        for row in [*data["by_copy"].values(), data["any_copy"], data["condensed"]]:
            self.assertEqual(row["matched"] + row["ambiguous"] + row["unlocated"],
                             row.get("eligible", data["eligible"]))
        for label, count, total in results(data):
            self.assertTrue(0 <= count <= total and total > 0, label)

    def test_detail_denominators(self):
        details = load_counts()["condensed"]["details"]
        for detail, n in (("wording", 129), ("circumstance", 106), ("question", 14)):
            self.assertEqual(set(details[detail]), set(GRADES))
            self.assertEqual(sum(details[detail].values()), n)
