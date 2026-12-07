"""
Lab16_J-dotcom319-1.py

Author: Jeffrey Antwi
Purpose: Read the monthly Ohio unemployment rate from OHUR.csv and plot it as a
         time-series line chart, saving the figure to ohio_unemployment.png.
Starter code: none. Data from FRED Economic Data,
              https://fred.stlouisfed.org/series/OHUR
Date: December 6, 2026
"""

import csv
from datetime import datetime

import matplotlib.pyplot as plt


def read_unemployment(filename):
    """Read the CSV and return a list of dates and a list of rates."""
    dates = []
    rates = []

    with open(filename, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        for i, row in enumerate(reader):
            if i == 0:
                # Header row: find the date column and the rate column.
                date_col = 0
                rate_col = 1
                for j, header in enumerate(row):
                    if "date" in header.lower():
                        date_col = j
                    elif header.lower() in ("ohur", "value", "rate"):
                        rate_col = j
                continue

            if not row:
                continue

            try:
                date = datetime.strptime(row[date_col].strip(), "%Y-%m-%d")
                rate = float(row[rate_col].strip().rstrip("."))
            except (ValueError, IndexError):
                # Blank or malformed month (FRED writes "." for missing data).
                continue

            dates.append(date)
            rates.append(rate)

    return dates, rates


def main():
    """Build the plot and save it as an image file."""
    try:
        dates, rates = read_unemployment("OHUR.csv")
    except FileNotFoundError:
        print("OHUR.csv not found. Put it in the same folder as this script.")
        return

    if not dates:
        print("No usable data was read from OHUR.csv.")
        return

    fig, ax = plt.subplots(figsize=(11, 6))
    ax.plot(dates, rates, linewidth=1.2, color="tab:blue")

    ax.set_title("Ohio Unemployment (by Month): 1976 - 2026", fontsize=16)
    ax.set_xlabel("Date", fontsize=12)
    ax.set_ylabel("Unemp Rate", fontsize=12)
    ax.grid(True, alpha=0.3)

    fig.autofmt_xdate()
    fig.tight_layout()
    fig.savefig("ohio_unemployment.png", dpi=150)


main()