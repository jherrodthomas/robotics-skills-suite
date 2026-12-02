"""Print the pump readings from data.csv as a table."""

import csv
from pathlib import Path

from tabulate import tabulate


def main():
    path = Path(__file__).with_name("data.csv")
    with path.open(encoding="utf-8", newline="") as csv_file:
        rows = list(csv.reader(csv_file))

    print(tabulate(rows, headers="firstrow", tablefmt="grid", disable_numparse=True))


if __name__ == "__main__":
    main()
