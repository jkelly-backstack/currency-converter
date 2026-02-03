#!/usr/bin/env python3
"""
Currency Converter - Convert between currencies with fixed rates.
"""

import argparse
import json
from datetime import datetime
from typing import Dict

# Fixed exchange rates (USD base, as of Feb 2026)
RATES = {
    'USD': 1.0,
    'EUR': 0.92,
    'GBP': 0.79,
    'JPY': 149.50,
    'CAD': 1.35,
    'AUD': 1.53,
    'CHF': 0.88,
    'CNY': 7.24,
    'INR': 83.12,
    'MXN': 17.15,
    'BRL': 4.97,
    'KRW': 1298.50,
    'SGD': 1.34,
    'HKD': 7.82,
    'NOK': 10.45,
    'SEK': 10.32,
    'DKK': 6.87,
    'NZD': 1.65,
    'ZAR': 18.65,
    'RUB': 92.50,
}


def convert(amount: float, from_currency: str, to_currency: str) -> float:
    """Convert amount between currencies."""
    from_curr = from_currency.upper()
    to_curr = to_currency.upper()
    
    if from_curr not in RATES:
        raise ValueError(f"Unknown currency: {from_curr}")
    if to_curr not in RATES:
        raise ValueError(f"Unknown currency: {to_curr}")
    
    # Convert to USD first, then to target
    usd = amount / RATES[from_curr]
    result = usd * RATES[to_curr]
    return round(result, 2)


def convert_batch(conversions: list) -> list:
    """Process multiple conversions."""
    results = []
    for conv in conversions:
        try:
            result = convert(conv['amount'], conv['from'], conv['to'])
            results.append({
                'from': conv['from'].upper(),
                'to': conv['to'].upper(),
                'amount': conv['amount'],
                'result': result,
                'timestamp': datetime.now().isoformat()
            })
        except ValueError as e:
            results.append({'error': str(e)})
    return results


def main():
    parser = argparse.ArgumentParser(
        description="Convert between currencies with fixed rates"
    )
    parser.add_argument('amount', type=float, nargs='?', help='Amount to convert')
    parser.add_argument('-f', '--from', default='USD', help='Source currency')
    parser.add_argument('-t', '--to', default='EUR', help='Target currency')
    parser.add_argument('-l', '--list', action='store_true', help='List supported currencies')
    parser.add_argument('-b', '--batch', help='Batch file (JSON)')
    parser.add_argument('-j', '--json', action='store_true', help='JSON output')
    
    args = parser.parse_args()
    
    if args.list:
        print("Supported currencies:")
        for code, rate in sorted(RATES.items()):
            print(f"  {code}: {rate}")
        return
    
    if args.batch:
        with open(args.batch, 'r') as f:
            conversions = json.load(f)
        results = convert_batch(conversions)
        print(json.dumps(results, indent=2))
        return
    
    if args.amount is not None:
        try:
            result = convert(args.amount, args.from, args.to)
            output = {
                'from': args.from.upper(),
                'to': args.to.upper(),
                'amount': args.amount,
                'result': result
            }
            print(json.dumps(output) if args.json else 
                  f"{args.amount} {args.from.upper()} = {result} {args.to.upper()}")
        except ValueError as e:
            print(f"Error: {e}")
        return
    
    parser.print_help()


if __name__ == "__main__":
    main()
