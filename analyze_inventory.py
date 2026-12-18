"""Report products whose stock is below their reorder threshold."""

import csv
import sys
from pathlib import Path


def main() -> int:
    csv_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("inventory_data.csv")
    try:
        with csv_path.open(newline="", encoding="utf-8-sig") as inventory_file:
            reader = csv.DictReader(inventory_file)
            required = {"product_id", "category", "stock_level", "reorder_threshold"}
            if not reader.fieldnames or not required.issubset(reader.fieldnames):
                print("Error: CSV must include product_id, category, stock_level, and reorder_threshold.", file=sys.stderr)
                return 2

            print("Products needing reorder:")
            found = False
            for line_number, row in enumerate(reader, start=2):
                stock_value = (row.get("stock_level") or "").strip()
                if not stock_value:
                    print(f"Warning: missing stock level for {row.get('product_id', '').strip()} on CSV line {line_number}.", file=sys.stderr)
                    continue
                try:
                    stock = 0 if stock_value.casefold() == "out of stock" else int(stock_value)
                    threshold = int(row["reorder_threshold"].strip())
                except (AttributeError, ValueError):
                    print(f"Warning: skipping invalid stock data on CSV line {line_number}.", file=sys.stderr)
                    continue
                if stock < threshold:
                    print(f"Product ID: {row['product_id'].strip()} | Category: {row['category'].strip()}")
                    found = True
            if not found:
                print("None")
    except OSError as error:
        print(f"Error reading {csv_path}: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

