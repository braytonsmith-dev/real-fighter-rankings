"""The curator's favorites page: list shape, names that resolve to the fight data, and last-five records."""
import pandas as pd
import pytest
import yaml

from mmalab import publish

ROOT = publish.ROOT


@pytest.fixture(scope="module")
def fav() -> dict:
    return yaml.safe_load((ROOT / "config" / "favorites.yaml").read_text())


def _bouts(results: list[tuple[float, str]]) -> pd.DataFrame:
    """One bout per result for "A", oldest first; every second bout lists him as the second fighter."""
    rows = []
    for i, (r, method) in enumerate(results):
        first = i % 2 == 0
        rows.append({"date": f"2026-01-{i + 1:02d}", "fighter_a": "A" if first else f"X{i}",
                     "fighter_b": f"X{i}" if first else "A", "result_a": r if first else 1 - r, "method": method})
    return pd.DataFrame(rows)


def test_list_shape(fav):
    groups = [fav["top_five"], fav["honorable_mentions"], fav["honorable_honorable_mentions"]]
    assert len(groups[0]) == 5 and len(groups[1]) == 5
    names = [n for g in groups for n in g]
    assert len(names) == len(set(names))


def test_every_name_is_in_the_fight_data(fav):
    bouts = pd.read_csv(ROOT / "data" / "processed" / "bouts.csv")
    known = set(bouts["fighter_a"]) | set(bouts["fighter_b"])
    names = fav["top_five"] + fav["honorable_mentions"] + fav["honorable_honorable_mentions"]
    assert [n for n in names if n not in known] == []


def test_last_five_counts_draws():
    b = _bouts([(1.0, "U-DEC"), (1.0, "SUB"), (0.0, "U-DEC"), (0.0, "U-DEC"), (1.0, "U-DEC"), (0.5, "M-DEC")])
    assert publish.last_five(b, "A") == ("2-2-1", "D1")


def test_last_five_skips_no_contests_and_omits_zero_draws():
    b = _bouts([(1.0, "SUB"), (1.0, "SUB"), (0.0, "SUB"), (1.0, "SUB"), (1.0, "SUB"), (0.5, "NC"), (float("nan"), "NC")])
    assert publish.last_five(b, "A") == ("4-1", "W2")
