import csv
from pathlib import Path
from statistics import stdev


def main():
    path = Path(__file__).with_name("data.csv")
    with path.open(encoding="utf-8", newline="") as csv_file:
        flows = [float(row["flow_l_min"]) for row in csv.DictReader(csv_file)]
    print(f"Sample standard deviation: {stdev(flows):.2f} L/min")


if __name__ == "__main__":
    main()
