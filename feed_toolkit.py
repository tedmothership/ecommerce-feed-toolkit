"""Local CSV catalog validation and price calculation."""
import argparse
import csv
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

def process(rows, markup):
    seen = set()
    for line, row in enumerate(rows, 2):
        sku = (row.get("sku") or "").strip()
        if not sku or sku in seen:
            raise ValueError(f"Line {line}: missing or duplicate SKU: {sku}")
        seen.add(sku)
        try:
            cost = Decimal(row["cost"])
            stock = int(row["stock"])
            if not cost.is_finite() or cost < 0 or stock < 0:
                raise ValueError()
        except (KeyError, InvalidOperation, ValueError, TypeError):
            raise ValueError(f"Line {line}: invalid cost or stock") from None
        yield {"sku": sku, "title": row.get("title", ""), "stock": stock,
               "price": str((cost * (1 + markup / 100)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source")
    parser.add_argument("output")
    parser.add_argument("--markup", type=Decimal, default=Decimal("35"))
    args = parser.parse_args()
    if not args.markup.is_finite() or args.markup < 0:
        parser.error("Markup must be finite and nonnegative")
    try:
        with open(args.source, encoding="utf-8-sig", newline="") as f:
            rows = list(process(csv.DictReader(f), args.markup))
        with open(args.output, "w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["sku", "title", "stock", "price"])
            writer.writeheader()
            writer.writerows(rows)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))

if __name__ == "__main__":
    main()
