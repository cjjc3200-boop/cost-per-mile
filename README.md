# Cost Per Mile

What your car really costs you — per mile and per year — built on AAA's 2025 driving-cost data.

![Cost per mile by vehicle type](charts/cost_per_mile.png)

## What it does

1. Reads vehicle cost data from `data/vehicle_costs.csv` (real AAA 2025 figures).
2. For a mileage you choose, works out your **annual** and **per-mile** cost.
3. Prints a ranked comparison across nine vehicle types.
4. Saves a bar chart to `charts/cost_per_mile.png`.

## The finding

The cheapest vehicle type in AAA's 2025 study costs **55.87¢ per mile** (Small Sedan); the most expensive costs **98.54¢ per mile** (Half-Ton Pickup). At 15,000 miles a year that is a gap of about **$6,400 every single year** — for driving the same distance.

The average across all nine types is **72.62¢ per mile**, or roughly **$10,900 a year** at 15,000 miles. AAA's own all-vehicles figure — which includes finance charges and depreciation across the whole new-car market — is **$11,577 a year**, about **$965 a month**.

## How to run it

```bash
pip install matplotlib
python main.py
```

Python 3.7+. `matplotlib` is the only dependency for the chart; the arithmetic is standard library.

Set your own mileage at the top of `main.py`:

```python
MILES_PER_YEAR = 15000
```

## Where the data comes from

**AAA's *Your Driving Costs* 2025** study — [newsroom.aaa.com](https://newsroom.aaa.com/2025/09/aaa-new-vehicle-costs-drop-to-11577/). The per-mile figures for each vehicle category are AAA's own 2025 averages.

> **The data describes a NEW car.** A used car you own outright is far cheaper per mile, because you pay no depreciation and no finance charges — the two biggest line items in AAA's total. This is a real limit of these numbers, not a footnote. The script's output is a new-car cost, and the README says so.

## File format

`data/vehicle_costs.csv`:

```
vehicle_type,cost_per_mile,year,source
```

## Files

```
cost-per-mile/
├── README.md
├── main.py
├── charts/
│   └── cost_per_mile.png
└── data/
    └── vehicle_costs.csv
```
