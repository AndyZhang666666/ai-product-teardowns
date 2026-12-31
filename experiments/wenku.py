"""Counterexamples for two proposed Wenku metrics. Invented text and counts only.
Run with Python 3. No network, company records or third-party packages.
"""
from decimal import Decimal
from fractions import Fraction

DRAFT = "展厅每周一闭馆，周二至周日开放。团体参观需要提前预约，散客不需要预约，凭当日票入场。"
REWRITE = "如果你是自己来看展，周二到周日拿着当天的票来就行。周一别跑空了。组团来的话，记得事先约好。"
CASES = [
    ("unchanged", DRAFT),
    ("one negation removed", DRAFT.replace("不需要", "需要")),
    ("same policy in ordinary speech", REWRITE),
]
# assigned people, any first payment in control, first payment via AI in
# treatment, first payment through any other route in treatment. Exclusive routes.
LEDGERS = [("new", 1000, 80, 50, 80), ("moved", 1000, 80, 50, 30)]


def distance(a, b):
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        nxt = [i]
        for j, y in enumerate(b, 1):
            nxt.append(min(row[j] + 1, nxt[-1] + 1, row[j - 1] + int(x != y)))
        row = nxt
    return row[-1]


def edit_rate(a, b):
    return Fraction(distance(a, b), max(len(a), len(b), 1))


def payment_delta(size, base, via_ai, other):
    assert size > 0 and 0 <= base <= size and 0 <= via_ai <= via_ai + other <= size
    return Fraction(via_ai + other - base, size)


if __name__ == "__main__":
    assert distance("不", "") == 1
    assert edit_rate("", "") == 0
    assert distance(DRAFT, CASES[1][1]) == 1
    assert edit_rate(DRAFT, REWRITE) > Fraction(3, 5)
    assert [payment_delta(*x[1:]) for x in LEDGERS] == [Fraction(1, 20), 0]
    for label, revision in CASES:
        rate = edit_rate(DRAFT, revision)
        print(label, distance(DRAFT, revision), "edits,", f"{float(rate):.1%}")
    for label, n, control, ai, other in LEDGERS:
        lift = payment_delta(n, control, ai, other)
        points = Decimal(lift.numerator * 100) / Decimal(lift.denominator)
        print(label, ai, "AI checkouts,", f"{points:+.1f}", "percentage points overall")
