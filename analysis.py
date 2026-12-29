"""Wording comparison and descriptive results for the diary case study."""

import json
import re
from pathlib import Path

GRADES = ("preserved", "less_specific", "changed", "uncertain", "unlocated")


def words(text):
    """Normalise Russian and English text, keeping word order and repetitions."""
    return re.findall(r"[а-яa-z0-9]+", text.casefold().replace("ё", "е"))


def compare_words(reference, rendering):
    """Compare token lists for the same occasion, using detailed copy C as reference."""
    if not reference:
        raise ValueError("The reference must contain words")
    if not rendering:
        return "unlocated"
    if reference == rendering:
        return "preserved"
    # Consume each reference token at most once, allowing gaps.
    remaining = iter(reference)
    if all(token in remaining for token in rendering):
        return "less_specific"
    return "changed"


def recover(grades):
    """Best grade for one detail across copies. An unmatched copy has no grade."""
    values = set(grades) - {None}
    if not values.issubset(GRADES):
        raise ValueError("Unknown detail grade")
    return next((grade for grade in GRADES if grade in values), None)


def load_counts():
    path = Path(__file__).with_name("counts.json")
    return json.loads(path.read_text(encoding="utf-8"))


def results(data):
    """Yield a label, numerator and eligible denominator for each comparison."""
    # RQ1–3. The same occasion can appear in more than one copy.
    total = data["eligible"]
    for copy, row in data["by_copy"].items():
        yield f"{copy} | Matched", row["matched"], total
        yield f"{copy} | Full wording among matches", row["full_wording"], row["matched"]
        # Matched answers without a reported caregiver cue supplying the answer.
        yield f"{copy} | Question identifiable", row["identified"], row["questions"]

    any_copy = data["any_copy"]
    matched = any_copy["matched"]
    yield "Any copy | Matched", matched, total
    yield "Any copy | Full wording among matches", any_copy["full_wording"], matched
    yield "Any copy | Full wording among all uses", any_copy["full_wording"], total
    yield "Any copy | Interpretive comment", any_copy["interpretive_comment"], matched
    yield "Any copy | Comparison across days", any_copy["comparison_across_days"], matched

    # RQ4. Compare copies A and B with the detailed copy C, one detail at a time.
    group = data["condensed"]
    n = group["matched"]
    yield "Condensed | Matched in A or B", n, group["eligible"]
    for detail, grades in group["details"].items():
        # Uncertain readings remain in the denominator.
        yield f"A or B vs C | Preserved {detail}", grades["preserved"], sum(grades.values())
    yield "C vs report | Full wording", group["full_wording_in_C_against_report"], n
    yield "Condensed | Interpretation without detail", group["interpretation_without_context_detail"], n


if __name__ == "__main__":
    for label, count, eligible in results(load_counts()):
        print(f"{label:<44} {count:>3}/{eligible:<3}  {count / eligible:>6.1%}")
