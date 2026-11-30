"""Check the A001566 index and valuation formulas with integer arithmetic."""
import argparse
import hashlib
import json
from math import isqrt
from pathlib import Path


def require(condition, explanation):
    if not condition:
        raise ValueError(explanation)


def rank(n):
    return (2 ** (n - 1) + 2) // 3


def pell_table(length):
    """Enumerate admissible solutions of X^2 - 5Y^2 = 4 in increasing order."""
    result = []
    x, y = 2, 0
    while len(result) < length:
        require(x * x - 5 * y * y == 4, "Pell invariant failed")
        if x % 10 == 7:
            t, h = (y - 1) // 2, (x + 3) // 10
            value = t * (t + 1) // 2
            require(value == h * (5 * h - 3) // 2, "polygonal formulas disagree")
            result.append(value)
        x, y = (3 * x + 5 * y) // 2, (x + 3 * y) // 2
    return result


def recurrence_table(length):
    """Use Ant King's separately published fifth-order recurrence for A046194."""
    terms = [1, 55, 121771, 5720653, 12625478965]
    while len(terms) < length:
        a, b, c, d, e = terms[-5:]
        terms.append(e + 103682 * (d - c) - b + a)
    return terms[:length]


def published_table(path):
    rows = []
    for line in path.read_text().splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        index, value = map(int, line.split())
        require(index == len(rows) + 1, "published table is not indexed from one")
        rows.append(value)
    require(len(rows) >= 22, "table too short for the question-mark entry")
    return rows


def check_positions(values):
    """Generate McGarvey's sequence directly and look its values up by value."""
    where = {value: i for i, value in enumerate(values, 1)}
    require(len(where) == len(values), "duplicate polygonal term")
    x, n, positions = 7, 1, []
    while True:
        n += 1
        x = x * x - 2
        value, remainder = divmod(x - 7, 40)
        require(remainder == 0, "normalization is not integral")
        if value > values[-1]:
            break
        observed = where.get(value)
        require(observed == rank(n), f"incorrect position at n={n}")
        positions.append(observed)
    return positions


def fibonacci(n):
    """Return F_n using fast doubling."""
    def pair(k):
        if k == 0:
            return 0, 1
        a, b = pair(k // 2)
        c, d = a * (2 * b - a), a * a + b * b
        return (d, c + d) if k % 2 else (c, d)
    return pair(n)[0]


def order_of_five(x):
    require(x > 0, "valuation requires a positive integer or more modular precision")
    exponent = 0
    while x % 5 == 0:
        exponent += 1
        x //= 5
    return exponent


def check_valuations(limit):
    """Evolve the original x recurrence modulo 40 times a sufficient power of 5."""
    precision = 5
    while precision <= 5 * limit:
        precision *= 5
    modulus = 40 * precision
    x, highest = 7, 0
    for n in range(2, limit + 1):
        x = (x * x - 2) % modulus
        b, remainder = divmod(x - 7, 40)
        require(remainder == 0, f"bad normalized residue at n={n}")
        observed = order_of_five(b)
        predicted = 0 if n % 2 == 0 else 1 + order_of_five((n - 1) // 2)
        require(observed == predicted, f"incorrect valuation at n={n}")
        highest = max(highest, observed)
    return highest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--oeis-table", type=Path, help="Colin Barker's A046194 b-file")
    args = parser.parse_args()
    external = published_table(args.oeis_table) if args.oeis_table else None
    length = len(external) if external is not None else 399
    terms = pell_table(length)
    require(terms == recurrence_table(length), "published recurrence and Pell list differ")
    if external is not None:
        require(terms == external, "Pell list differs from published b-file")
    direct = []
    for h in range(1, 5001):
        polygonal = h * (5 * h - 3) // 2
        if isqrt(8 * polygonal + 1) ** 2 == 8 * polygonal + 1:
            direct.append(polygonal)
    require(direct == terms[:len(direct)], "direct enumeration disagrees")
    positions = check_positions(external if external is not None else terms)
    x = 7
    for n in range(2, 17):
        x = x * x - 2
        a, b = 2 ** n - 2, 2 ** n + 2
        require(x - 7 == 5 * fibonacci(a) * fibonacci(b), f"factorization at n={n}")
    limit = 1_000_000
    report = {
        "polygonal_terms_checked": length,
        "positive_heptagonal_indices_scanned_directly": 5000,
        "positions_found_by_value": positions,
        "value_at_position_22": str(terms[21]),
        "exact_fibonacci_factorization_checked_n": [2, 16],
        "valuation_checked_n": [2, limit],
        "maximum_power_of_five_observed": check_valuations(limit),
    }
    if args.oeis_table:
        report["oeis_bfile_sha256"] = hashlib.sha256(args.oeis_table.read_bytes()).hexdigest()
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
