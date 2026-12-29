"""Search verified equity research downloads using only the standard library."""
import argparse
import csv
from pathlib import Path


def load():
    with Path(__file__).with_name("catalog.csv").open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def search(rows, terms, sector=None):
    for row in rows:
        if sector and sector.casefold() not in row["sector"].casefold():
            continue
        if all(term.casefold() in " ".join(row.values()).casefold() for term in terms):
            yield row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("terms", nargs="*", help="Match all terms in each record")
    parser.add_argument("--sector", help="Restrict results to a sector")
    parser.add_argument("--sectors", action="store_true", help="List sectors and exit")
    args = parser.parse_args()
    rows = load()
    if args.sectors:
        print("\n".join(sorted({row["sector"] for row in rows})))
        return
    for row in search(rows, args.terms, args.sector):
        print(f'{row["project"]} · {row["sector"]}')
        print(row["research_use"])
        print(row["url"], end="\n\n")


if __name__ == "__main__":
    main()
