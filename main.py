#!/usr/bin/env python3
"""What a car really costs per mile and per year, from AAA driving-cost data.

Usage:
    pip install matplotlib
    python main.py

Reads: data/vehicle_costs.csv
Columns: vehicle_type, cost_per_mile, year, source
"""

import csv
import os
import sys

DATA_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "data", "vehicle_costs.csv"
)
CHART_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "charts", "cost_per_mile.png"
)

MILES_PER_YEAR = 15000


def load_costs(path):
    """Return a list of (vehicle_type, cost_per_mile) tuples."""
    if not os.path.exists(path):
        print("Data file not found: %s" % path)
        print("See README.md for the format.")
        return []
    items = []
    with open(path, newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            try:
                cost = float(row["cost_per_mile"])
            except (KeyError, TypeError, ValueError):
                continue
            name = (row.get("vehicle_type") or "").strip()
            if name:
                items.append((name, cost))
    return items


def main():
    items = load_costs(DATA_FILE)
    if not items:
        print("No vehicle cost data. The file is empty or unreadable.")
        return 0

    print("Cost Per Mile -- AAA 2025 Driving Costs")
    print("-" * 62)
    print("Assuming %s miles a year.\n" % format(MILES_PER_YEAR, ","))

    rows = sorted(items, key=lambda x: x[1])
    print("%-22s %10s %16s" % ("Vehicle type", "Per mile", "Per year"))
    print("-" * 62)
    for name, cost in rows:
        print(
            "%-22s %9.2f¢ %15s"
            % (name, cost, "$%s" % format(cost * MILES_PER_YEAR / 100.0, ",.0f"))
        )

    cheapest = rows[0]
    dearest = rows[-1]
    gap_cents = dearest[1] - cheapest[1]
    gap_year = gap_cents * MILES_PER_YEAR / 100.0
    avg = sum(c for _, c in rows) / len(rows)

    print()
    print("Average across all types: %.2f¢/mile (≈ $%s/year)"
          % (avg, format(avg * MILES_PER_YEAR / 100.0, ",.0f")))
    print("Cheapest: %s at %.2f¢" % (cheapest[0], cheapest[1]))
    print("Dearest:  %s at %.2f¢" % (dearest[0], dearest[1]))
    print(
        "Gap: %s a year for the same miles driven."
        % ("$%s" % format(gap_year, ",.0f"))
    )

    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("\nmatplotlib not installed -- skipping chart.")
        print("Install it with: pip install matplotlib")
        return 0

    names = [r[0] for r in rows]
    values = [r[1] for r in rows]
    plt.figure(figsize=(10, 6))
    plt.barh(names, values, color="#c1440e")
    plt.xlabel("Cost per mile (cents)")
    plt.title("What a new car costs to drive, per mile -- AAA 2025")
    plt.grid(axis="x", alpha=0.3)
    plt.tight_layout()
    os.makedirs(os.path.dirname(CHART_FILE), exist_ok=True)
    plt.savefig(CHART_FILE, dpi=150)
    print("\nChart saved to %s" % CHART_FILE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
