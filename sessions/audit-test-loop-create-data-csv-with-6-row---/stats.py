import csv
from pathlib import Path
from statistics import mean


def main():
    path = Path(__file__).with_name("data.csv")
    with path.open(encoding="utf-8", newline="") as csv_file:
        rows = list(csv.DictReader(csv_file))

    flows = [float(row["flow_l_min"]) for row in rows]
    temperatures = [float(row["temperature_c"]) for row in rows]

    print(f"Mean flow: {mean(flows):.1f} L/min")
    print(f"Max flow: {max(flows):.1f} L/min")
    print(f"Min flow: {min(flows):.1f} L/min")
    print(f"Mean temperature: {mean(temperatures):.1f} °C")
    print(f"Max temperature: {max(temperatures):.1f} °C")
    print(f"Min temperature: {min(temperatures):.1f} °C")


if __name__ == "__main__":
    main()
