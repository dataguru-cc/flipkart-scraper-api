"""Flipkart scraper API: DataGuru Python SDK example.

Runs DataGuru's Flipkart APIs and prints the JSON they return:
  - Flipkart Product Details: $0.0022 per successful request ($2.20 per 1,000)
  - Flipkart Product Search: $0.0012 per successful request ($1.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py flipkart-product-details
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def flipkart_product_details(dg):
    """Flipkart Product Details: Get product details from a Flipkart product URL, including price and MRP, ratings with breakdown, specifications, images, seller, delivery and featured reviews."""
    return dg.call(
        "flipkart-product-details",
        product_url="https://www.flipkart.com/apple-iphone-17-black-256-gb/p/itmc61b40459dd98?pid=MOBHQV9YCUG4ZQZK",
    )


def flipkart_product_search(dg):
    """Flipkart Product Search: Search Flipkart (India) by keyword and get matching products with titles, prices in INR, discounts, ratings, key specifications, images and badges."""
    return dg.call(
        "flipkart-product-search",
        query="iphone",
    )


EXAMPLES = {
    "flipkart-product-details": flipkart_product_details,
    "flipkart-product-search": flipkart_product_search,
}
DEFAULT = ['flipkart-product-details', 'flipkart-product-search']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
