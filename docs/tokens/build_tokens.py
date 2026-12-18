"""Generate docs/docs/tokens.md from tokens.yml + tokens.template.md.

Usage (from the repo root):
    ./venv/bin/python docs/tokens/build_tokens.py           # write docs/docs/tokens.md
    ./venv/bin/python docs/tokens/build_tokens.py --check   # exit 1 if tokens.md is out of date

All arithmetic is exact (Decimal); figures are rounded half-up to 2 places only for display.
"""
import re
import sys
from decimal import Decimal, ROUND_HALF_UP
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


def D(x):
    return Decimal(str(x))


def money(x):
    """274877906944 -> '274,877,906,944.00'"""
    return f"{D(x).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP):,}"


def pct(x):
    """10 -> '10', 6.5 -> '6.5'"""
    return f"{D(x).normalize():f}"


def signed_pct(x):
    return f"+{pct(x)}%" if x > 0 else f"{pct(x)}%"


def table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "|".join("---" for _ in header) + "|"]
    out += ["| " + " | ".join(r) + " |" for r in rows]
    return "\n".join(out)


def validate(c):
    errors = []
    w = c["year_weighting_percent"]
    if len(w) != c["schedule_years"]:
        errors.append(f"year_weighting_percent has {len(w)} entries, schedule_years is {c['schedule_years']}")
    if sum(D(x) for x in w) != 0:
        errors.append(f"year_weighting_percent must sum to 0 (sums to {sum(D(x) for x in w)})")
    a = c["allocation_percent"]
    if sum(D(x) for x in a.values()) != 100:
        errors.append(f"allocation_percent must sum to 100 (sums to {sum(D(x) for x in a.values())})")
    if sum(D(x) for x in c["network_release_percent"]) != D(a["network"]):
        errors.append("network_release_percent must sum to allocation_percent.network")
    if len(c["network_release_percent"]) > c["schedule_years"]:
        errors.append("network_release_percent covers more years than schedule_years")
    if sum(D(x) for x in c["development_split_percent"].values()) != D(a["development"]):
        errors.append("development_split_percent must sum to allocation_percent.development")
    if c["weighting_list_basis"] not in ("total_supply", "validators"):
        errors.append("weighting_list_basis must be total_supply or validators")
    if errors:
        sys.exit("tokens.yml is inconsistent:\n  - " + "\n  - ".join(errors))


def build(c):
    validate(c)
    years = c["schedule_years"]
    total = D(2) ** c["total_supply_exponent"]
    a = {k: D(v) / 100 for k, v in c["allocation_percent"].items()}
    weights = [D(w) / 100 for w in c["year_weighting_percent"]]
    rate = D(c["inflation_percent"]) / 100

    validators_total = total * a["validators"]
    development_total = total * a["development"]
    network_total = total * a["network"]

    creatable = [validators_total / years * (1 + w) for w in weights]
    development = [development_total] + [D(0)] * (years - 1)
    network_pcts = c["network_release_percent"]
    network = [total * D(p) / 100 for p in network_pcts] + [D(0)] * (years - len(network_pcts))
    per_year_total = [creatable[i] + development[i] + network[i] for i in range(years)]

    # Weighting list
    basis = total if c["weighting_list_basis"] == "total_supply" else validators_total
    lines = []
    for i, w in enumerate(c["year_weighting_percent"]):
        label = f"{pct(w)}% extra in" if w > 0 else f"{pct(w)}% in"
        lines.append(f"- {label} Year-{i + 1} `= {money(basis / years * (1 + weights[i]))}`")
    weighting_list = "\n".join(lines)

    # Network release list
    lines = []
    for i, p in enumerate(network_pcts):
        if i == 0:
            text = f"{pct(p)}% of the supply becomes available."
        elif i == len(network_pcts) - 1:
            text = f"A final {pct(p)}% of the supply becomes available."
        else:
            text = f"An additional {pct(p)}% of the supply becomes available."
        lines.append(f"* Year {i + 1}: {text}")
    network_release_list = "\n".join(lines)

    # Inflation table (years after the schedule)
    n = c["inflation_table_years"]
    fortnights = c["periods_per_year_fortnight"]
    supply, cols = total, []
    for k in range(n):
        added = supply * rate
        supply += added
        cols.append((years + 1 + k, supply, added))
    inflation_table = table(
        ["Tokens Added"] + [f"Year {y}" for y, _, _ in cols],
        [
            ["Total"] + [money(s) for _, s, _ in cols],
            ["Pr. Year"] + [money(x) for _, _, x in cols],
            ["Pr. Month"] + [money(x / 12) for _, _, x in cols],
            ["Pr. Fortnight"] + [money(x / fortnights) for _, _, x in cols],
        ],
    )

    # Full breakdown
    breakdown_table = table(
        ["", "Tokens", "%"],
        [
            ["**Total Tokens**", money(total), "100%"],
            ["Development Allocation", money(development_total), f"{pct(c['allocation_percent']['development'])}%"],
            ["Graphchain Network Tokens", money(network_total), "(" + "+".join(pct(p) for p in network_pcts) + ")%"],
            [f"Validator Creatable ({years}-Year Schedule)", money(validators_total), f"{pct(c['allocation_percent']['validators'])}%"],
        ],
    )

    # Allocation over the schedule
    allocation_table = table(
        [""] + [f"Year-{i + 1} ({signed_pct(w) if w else '0%'})" for i, w in enumerate(c["year_weighting_percent"])] + ["Total"],
        [
            ["**Creatable**"] + [money(x) for x in creatable] + [money(sum(creatable))],
            ["**Development Allocation**"] + [money(x) for x in development] + [money(sum(development))],
            ["**Graphchain Network Tokens**"] + [money(x) for x in network] + [money(sum(network))],
            ["**Total**"] + [money(x) for x in per_year_total] + [f"**{money(sum(per_year_total))}**"],
        ],
    )
    if sum(per_year_total) != total:
        sys.exit(f"schedule totals {sum(per_year_total)}, expected {total}")

    values = {
        "schedule_years": str(years),
        "schedule_years_word": WORDS.get(years, str(years)),
        "total_supply_exponent": str(c["total_supply_exponent"]),
        "total_supply_int": f"{int(total):,}",
        "inflation_percent": pct(c["inflation_percent"]),
        "inflation_rate": f"{rate.normalize():f}" if rate < 1 else str(rate),
        "validators_percent": pct(c["allocation_percent"]["validators"]),
        "development_percent": pct(c["allocation_percent"]["development"]),
        "network_percent": pct(c["allocation_percent"]["network"]),
        "initial_investors_percent": pct(c["development_split_percent"]["initial_investors"]),
        "initial_developers_percent": pct(c["development_split_percent"]["initial_developers"]),
        "weighting_list": weighting_list,
        "network_release_list": network_release_list,
        "inflation_table": inflation_table,
        "breakdown_table": breakdown_table,
        "allocation_table": allocation_table,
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
