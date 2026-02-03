# Currency Converter

Convert between currencies with fixed exchange rates.

## Features

- 20+ supported currencies
- Batch conversion from JSON
- JSON output for automation
- Zero dependencies

## Usage

### Basic conversion
```bash
python currency_converter.py 100 -f USD -t EUR
# Output: 100 USD = 92.0 EUR
```

### List currencies
```bash
python currency_converter.py --list
```

### Batch conversion
```bash
python currency_converter.py -b conversions.json --json
```

### JSON output
```bash
python currency_converter.py 100 -f USD -t GBP --json
```

## Supported Currencies

USD, EUR, GBP, JPY, CAD, AUD, CHF, CNY, INR, MXN, BRL, KRW, SGD, HKD, NOK, SEK, DK, NZD, ZAR, RUB

## Use Cases

- Invoice conversion
- E-commerce pricing
- Travel planning
- Financial reporting

## Note

Uses fixed rates as of Feb 2026. For real-time rates, connect to an exchange rate API.

## Support

If this tool helps you, consider supporting development:
- GitHub Sponsors: @aidencole
- Ko-fi: ko-fi.com/aidencole
