"""Generate docs/docs/tokens.md from tokens.yml + tokens.template.md.

Usage (from the repo root):
    ./venv/bin/python docs/tokens/build_tokens.py           # write docs/docs/tokens.md
    ./venv/bin/python docs/tokens/build_tokens.py --check   # exit 1 if tokens.md is out of date

Token amounts are whole tokens. Splits use the largest-remainder method so that the
rounded parts always add up exactly to the whole; the script asserts this for every
table before writing anything.
"""
import re
import sys
from decimal import Decimal, ROUND_HALF_UP, ROUND_FLOOR
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
DATA = HERE / "tokens.yml"
TEMPLATE = HERE / "tokens.template.md"
OUTPUT = HERE.parent / "docs" / "tokens.md"

HEADER = (
    "<!-- GENERATED FILE: do not edit. Change docs/tokens/tokens.yml or "
    "docs/tokens/tokens.template.md, then run docs/tokens/build_tokens.py -->\n"
)
WORDS = {1: "One", 2: "Two", 3: "Three", 4: "Four", 5: "Five", 6: "Six",
         7: "Seven", 8: "Eight", 9: "Nine", 10: "Ten"}
LABELS = {
    "initial_investors": "Initial investors",
    "initial_developers": "Initial developers",
    "network_development": "Network development",
    "validator_rewards": "Validator rewards",
}
LAUNCH = ("initial_investors", "initial_developers")


def D(x):
    return Decimal(str(x))


def split(total, weights):
    """Split integer `total` in proportion to `weights`, as integers summing exactly to `total`
    (largest-remainder method; ties go to the earlier part)."""
    total = int(total)
    wsum = sum(D(w) for w in weights)
    exact = [D(total) * D(w) / wsum for w in weights]
    parts = [int(x.to_integral_value(rounding=ROUND_FLOOR)) for x in exact]
    order = sorted(range(len(weights)), key=lambda i: (-(exact[i] - parts[i]), i))
    for i in order[: total - sum(parts)]:
        parts[i] += 1
    assert sum(parts) == total
    return parts


def tokens(n):
    return f"{int(n):,}"


def avg(x):
    return f"{D(x).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP):,}"


def pct(x):
    """10 -> '10', 6.5 -> '6.5'"""
    return f"{D(x).normalize():f}"


def weight_label(w):
    return f"+{pct(w)}%" if w > 0 else f"{pct(w)}%".replace("-", "−")


def table(header, rows, align=None):
    align = align or ["---"] + ["--:"] * (len(header) - 1)
    out = ["| " + " | ".join(header) + " |", "|" + "|".join(align) + "|"]
    out += ["| " + " | ".join(r) + " |" for r in rows]
    return "\n".join(out)


def validate(c):
    errors = []
    a = c["allocation_percent"]
    if set(a) != set(LABELS):
        errors.append(f"allocation_percent keys must be {sorted(LABELS)}")
    if sum(D(x) for x in a.values()) != 100:
        errors.append(f"allocation_percent must sum to 100 (sums to {sum(D(x) for x in a.values())})")
    w = c["year_weighting_percent"]
    if len(w) != c["schedule_years"]:
        errors.append(f"year_weighting_percent has {len(w)} entries, schedule_years is {c['schedule_years']}")
    if sum(D(x) for x in w) != 0:
        errors.append(f"year_weighting_percent must sum to 0 (sums to {sum(D(x) for x in w)})")
    n = c["network_release_percent"]
    if sum(D(x) for x in n) != D(a["network_development"]):
        errors.append("network_release_percent must sum to allocation_percent.network_development")
    if len(n) > c["schedule_years"]:
        errors.append("network_release_percent covers more years than schedule_years")
    if errors:
        sys.exit("tokens.yml is inconsistent:\n  - " + "\n  - ".join(errors))


def build(c):
    validate(c)
    years = c["schedule_years"]
    total = 2 ** c["total_supply_exponent"]
    pcts = c["allocation_percent"]
    keys = list(LABELS)

    # 1. Supply -> allocations
    alloc = dict(zip(keys, split(total, [pcts[k] for k in keys])))
    expected = c.get("expected_allocation_tokens")
    if expected and {k: int(v) for k, v in expected.items()} != alloc:
        sys.exit(f"calculated allocation {alloc} differs from expected_allocation_tokens {expected}")

    # 2. Allocations -> years
    validator_years = split(alloc["validator_rewards"], [100 + D(w) for w in c["year_weighting_percent"]])
    net_pcts = c["network_release_percent"]
    network_years = split(alloc["network_development"], net_pcts) + [0] * (years - len(net_pcts))
    launch_years = {k: [alloc[k]] + [0] * (years - 1) for k in LAUNCH}
    rows = {
        "initial_investors": launch_years["initial_investors"],
        "initial_developers": launch_years["initial_developers"],
        "network_development": network_years,
        "validator_rewards": validator_years,
    }
    year_totals = [sum(rows[k][i] for k in keys) for i in range(years)]

    # Reconciliation checks: every row and column adds up exactly.
    for k in keys:
        assert sum(rows[k]) == alloc[k], k
    assert sum(year_totals) == sum(alloc.values()) == total

    allocation_table = table(
        ["Allocation", "Percentage", "Tokens"],
        [[LABELS[k], f"{pct(pcts[k])}%", tokens(alloc[k])] for k in keys]
        + [["**Total**", "**100%**", f"**{tokens(total)}**"]],
    )

    weighting_list = "\n".join(
        f"- Year {i + 1} ({weight_label(w)}): `{tokens(validator_years[i])}`"
        for i, w in enumerate(c["year_weighting_percent"])
    )

    launch_list = "\n".join(f"* {pct(pcts[k])}% (`{tokens(alloc[k])}`): {LABELS[k]}" for k in LAUNCH)

    lines = []
    for i, p in enumerate(net_pcts):
        lead = "" if i == 0 else ("A final " if i == len(net_pcts) - 1 else "An additional ")
        lines.append(f"* Year {i + 1}: {lead}{pct(p)}% of the total supply (`{tokens(network_years[i])}`) becomes available.")
    network_release_list = "\n".join(lines)

    # 3. Inflation after the schedule, on the whole-token supply
    rate = D(c["inflation_percent"]) / 100
    months, fortnights = c["periods_per_year_month"], c["periods_per_year_fortnight"]
    supply, cols = total, []
    for k in range(c["inflation_table_years"]):
        added = int((D(supply) * rate).to_integral_value(rounding=ROUND_HALF_UP))
        supply += added
        cols.append((years + 1 + k, supply, added))
    inflation_table = table(
        [""] + [f"Year {y}" for y, _, _ in cols],
        [
            ["Total supply (end of year)"] + [tokens(s) for _, s, _ in cols],
            ["Tokens added per year"] + [tokens(a) for _, _, a in cols],
            [f"Per month (avg., {months}/yr)"] + [avg(D(a) / months) for _, _, a in cols],
            [f"Per fortnight (avg., {fortnights}/yr)"] + [avg(D(a) / fortnights) for _, _, a in cols],
        ],
    )

    schedule_table = table(
        [""] + [f"Year {i + 1} ({weight_label(w) if w else '0%'})" for i, w in enumerate(c["year_weighting_percent"])] + ["Total"],
        [[LABELS[k]] + [tokens(x) for x in rows[k]] + [tokens(alloc[k])] for k in keys]
        + [["**Total**"] + [f"**{tokens(x)}**" for x in year_totals] + [f"**{tokens(total)}**"]],
    )

    launch_pct = sum(D(pcts[k]) for k in LAUNCH)
    values = {
        "schedule_years": str(years),
        "schedule_years_word": WORDS.get(years, str(years)),
        "total_supply_exponent": str(c["total_supply_exponent"]),
        "total_supply": tokens(total),
        "validators_percent": pct(pcts["validator_rewards"]),
        "validators_tokens": tokens(alloc["validator_rewards"]),
        "launch_percent": pct(launch_pct),
        "launch_tokens": tokens(sum(alloc[k] for k in LAUNCH)),
        "network_percent": pct(pcts["network_development"]),
        "network_tokens": tokens(alloc["network_development"]),
        "inflation_percent": pct(c["inflation_percent"]),
        "inflation_rate": f"{rate.normalize():f}",
        "months": str(months),
        "fortnights": str(fortnights),
        "allocation_table": allocation_table,
        "weighting_list": weighting_list,
        "launch_list": launch_list,
        "network_release_list": network_release_list,
        "inflation_table": inflation_table,
        "schedule_table": schedule_table,
    }

    def fill(m):
        key = m.group(1)
        if key not in values:
            sys.exit(f"tokens.template.md uses unknown placeholder {{{{{key}}}}}")
        return values[key]

    return HEADER + re.sub(r"\{\{(\w+)\}\}", fill, TEMPLATE.read_text())


def main():
    config = yaml.safe_load(DATA.read_text())
    page = build(config)
    if "--check" in sys.argv:
        if OUTPUT.read_text() != page:
            sys.exit(f"{OUTPUT} is out of date: run docs/tokens/build_tokens.py")
        print(f"{OUTPUT} is up to date")
        return
    OUTPUT.write_text(page)
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
