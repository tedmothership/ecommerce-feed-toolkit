# Ecommerce Feed Toolkit

A lightweight, local-first product catalog utility for independent merchants and developers. Early-stage prototype.

## Features available today

- CSV catalog import and export
- Duplicate and missing SKU detection
- Nonnegative cost and stock validation
- Decimal-based percentage markup calculations

## Quick start

Requires Python 3.10 or later; no third-party dependencies.

```sh
python feed_toolkit.py examples/catalog.csv output.csv --markup 35
python -m unittest -v
```

Input columns: `sku,title,cost,stock`. Output columns: `sku,title,stock,price`. A cost of 100 with 35% markup produces 135.00. Markup is not gross margin; tax is not calculated. Use one currency per catalog.

See [getting started](docs/getting-started.md), [roadmap](ROADMAP.md) and [contributing](CONTRIBUTING.md).

## Project status

Newly published prototype; adoption metrics are not yet established. Platform integrations, additional formats and a web UI are planned, not currently available.

## License

MIT. Sample data is synthetic. Never commit customer data or API credentials.
