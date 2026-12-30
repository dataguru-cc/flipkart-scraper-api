# Flipkart Scraper API

Scrape Flipkart with a JSON API. This repo has working Python examples for DataGuru's Flipkart scraper APIs: Flipkart Product Details and Flipkart Product Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0008 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Flipkart APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Flipkart Product Details](#flipkart-product-details) | Get product details from a Flipkart product URL, including price and MRP, ratings with breakdown, specifications, images, seller, delivery and featured reviews. | $0.0008 | [https://dataguru.cc/apis/flipkart-product-details/](https://dataguru.cc/apis/flipkart-product-details/) |
| [Flipkart Product Search](#flipkart-product-search) | Search Flipkart (India) by keyword and get matching products with titles, prices in INR, discounts, ratings, key specifications, images and badges. | $0.0008 | [https://dataguru.cc/apis/flipkart-product-search/](https://dataguru.cc/apis/flipkart-product-search/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/flipkart-scraper-api.git
cd flipkart-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py flipkart-product-details
```

## Examples

Every example covers all 2 Flipkart APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O flipkart.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Flipkart Product Details

Get product details from a Flipkart product URL, including price and MRP, ratings with breakdown, specifications, images, seller, delivery and featured reviews.

- Endpoint: `POST https://api.dataguru.cc/api/v1/flipkart/products/details`
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/flipkart-product-details/
- Documentation: https://dataguru.cc/documentation/flipkart-product-details/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `product_url` | string | yes | Full Flipkart product URL (e.g. https://www.flipkart.com/apple-iphone-17-black-256-gb/p/itmc61b40459dd98?pid=MOBHQV9YCUG4ZQZK). |

**Response fields:** `product_id`, `listing_id`, `title`, `brand`, `url`, `category`, `price`, `rating`, `images`, `selected_options`, `specifications`, `availability`, `seller`, `delivery`, `return_policy`, `top_reviews`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/flipkart/products/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://www.flipkart.com/apple-iphone-17-black-256-gb/p/itmc61b40459dd98?pid=MOBHQV9YCUG4ZQZK"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "product_id": "MOBHQV9YCUG4ZQZK",
  "listing_id": "LSTMOBHQV9YCUG4ZQZKUTWGGY",
  "title": "Apple iPhone 17 (Black, 256 GB)",
  "brand": "APPLE",
  "url": "https://www.flipkart.com/apple-iphone-17-black-256-gb/p/itmc61b40459dd98?pid=MOBHQV9YCUG4ZQZK",
  "category": "mobile",
  "price": {
    "current_price": 89100,
    "original_price": 99900,
    "discount_percent": 11,
    "currency": "INR"
  },
  "rating": {
    "average": 4.6,
    "rating_count": 53085,
    "review_count": 3638,
    "distribution": {
      "1": 2175,
      "2": 523,
      "3": 1419,
      "4": 7014,
      "5": 41954
    },
    "aspects": {
      "Camera": 4.7,
      "Battery": 4.3,
      "Display": 4.8,
      "Design": 4.7,
      "Performance": 4.7,
      "Build Quality": 4.7,
      "Value for Money": 4.4
    }
  },
  "images": [
    "https://rukmini1.flixcart.com/image/1500/1500/xif0q/mobile/2/p/o/-original-imahqvad9pbyujab.jpeg?q=70",
    "https://rukmini1.flixcart.com/image/1500/1500/xif0q/mobile/4/e/y/-original-imahqvadygyzsfr5.jpeg?q=70",
    "https://rukmini1.flixcart.com/image/1500/1500/xif0q/mobile/n/v/n/-original-imahqvadqh5zrrdr.jpeg?q=70",
    "https://rukmini1.flixcart.com/image/1500/1500/xif0q/mobile/d/x/q/-original-imahqvadkkaxhnv4.jpeg?q=70",
    "https://rukmini1.flixcart.com/image/1500/1500/xif0q/mobile/4/z/j/-original-imahqvadk3wyfgrk.jpeg?q=70"
  ],
  "selected_options": [
    {
      "name": "color",
      "value": "Black"
    },
    {
      "name": "storage & ram",
      "value": "256 GB"
    }
  ],
  "specifications": [
    {
      "section": "Other Details",
      "specs": {
        "Smartphone": "Yes",
        "Mobile Tracker": "Yes",
        "Social Networking Phone": "Yes",
        "Instant Message": "Yes",
        "Business Phone": "Yes",
        "Java Application": "No",
        "Removable Battery": "No",
        "JAVA Support": "No",
        "MMS": "Yes",
        "SMS": "Yes",
        "Keypad": "No",
        "Voice Input": "Yes",
        "Graphics PPI": "460 PPI",
        "Predictive Text Input": "Yes",
        "Sensors": "Face ID, Barometer, High Dynamic Range Gyro, High G Accelerometer, Proximity Sensor, Dual Ambient Light Sensors",
        "Supported Languages": "English (Australia, UK, US), Chinese (Simplified, Traditional, Traditional - Hong Kong), French (Canada, France), German, Italian, Japanese, Korean, Spanish (Latin America, Spain), Arabic, Bulgarian, Catalan, Croatian, Czech, Danish, Dutch, Finnish, Greek, Hebrew, Hindi, Hungarian, Indonesian, Kazakh, Malay, Norwegian, Polish, Portuguese (Brazil, Portugal), Romanian, Russian, Slovak, Swedish…",
        "Browser": "Safari",
        "Important Apps": "Apple Store, App Store, Books, Calculator, Calendar, Camera, Clips, Clock, Compass, Contacts, FaceTime, Files, Find My, Fitness, Freeform, GarageBand, Health, Home, iMovie, iTunes Store, KeyNote, Magnifier, Mail, Maps, Measure, Messages, Music, News, Notes, Numbers, Pages, Passwords, Phone, Photos, Podcasts, Reminders, Safari, Settings, Shortcuts, Stocks, Tips, Translate, TV, Voice Memos, Wallet…",
        "GPS Type": "GPS, GLONASS, GALILEO, QZSS, BEIDOU, NAVIC"
      }
    },
    {
      "section": "General",
      "specs": {
        "Brand": "Apple",
        "In The Box": "Handset, USB C Charge Cable (1m), Documentation",
        "Model Number": "MG6J4HN/A",
        "Model Name": "iPhone 17",
        "Color": "Black",
        "Browse Type": "Smartphones",
        "SIM Type": "Dual Sim",
        "Hybrid Sim Slot": "No",
        "Touchscreen": "Yes",
        "OTG Compatible": "No",
        "Quick Charging": "Yes",
        "Additional Content": "iOS 26",
        "Sound Enhancements": "Built-in Stereo Speaker",
        "Headset Present": "No",
        "Dolby Speakers": "Yes",
        "VR Compatible": "No",
        "Phablet": "No"
      }
    },
    {
      "section": "Connectivity Features",
      "specs": {
        "Network Type": "5G, 4G VOLTE, 4G, 3G, 2G",
        "Supported Networks": "5G, 4G VoLTE, 4G LTE, UMTS, GSM",
        "Internet Connectivity": "5G, 4G, 3G, Wi-Fi, EDGE",
        "3G": "Yes",
        "GPRS": "Yes",
        "Micro USB Port": "Yes",
        "Micro USB Version": "USB 2 (Type C)",
        "Mini USB Port": "No",
        "Bluetooth Support": "Yes",
        "Bluetooth Version": "v6.0",
        "Wi-Fi": "Yes",
        "Wi-Fi Hotspot": "Yes",
        "NFC": "Yes",
        "USB Tethering": "Yes",
        "TV Out": "Yes",
        "Infrared": "No",
        "USB Connectivity": "Yes",
        "EDGE": "Yes",
        "Map Support": "Yes",
        "GPS Support": "Yes"
      }
    }
  ],
  "availability": {
    "in_stock": true,
    "status": "IN_STOCK"
  },
  "seller": {
    "name": "GRAHGOODS RETAIL",
    "rating": 4.8,
    "id": "cefe51c4e5b94709"
  },
  "delivery": {
    "min_days": 3,
    "max_days": 3,
    "cash_on_delivery": true
  },
  "return_policy": "Returns are not permitted. We offer a 7 days replacement-only policy.",
  "top_reviews": [
    {
      "title": "Terrific",
      "rating": 5,
      "author": "Flipkart Customer",
      "date": "2025-11-15",
      "text": "Worth buy"
    },
    {
      "title": "Super!",
      "rating": 5,
      "author": "Varsha Chaudhary",
      "date": "2026-01-27",
      "text": "One of the best phone 👍"
    },
    {
      "title": "Highly recommended",
      "rating": 5,
      "author": "Yoga Narasimha",
      "date": "2026-06-10",
      "text": "I Purchased an Iphone 17 My Dream But After I purchased it I Lost My Iphone 17 just 2 days In Buss Stand, But I am Paying EMI On Flipkart I am Very Disappointed God Is Some Dream Taking 😫 , Please Everyone When Buying Iphone Please Careful,Any Buss Stand and Crowd Plases....."
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Flipkart Product Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Flipkart Product Search

Search Flipkart (India) by keyword and get matching products with titles, prices in INR, discounts, ratings, key specifications, images and badges.

- Endpoint: `POST https://api.dataguru.cc/api/v1/flipkart/products/search`
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/flipkart-product-search/
- Documentation: https://dataguru.cc/documentation/flipkart-product-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of search results to return (up to 40). Default: `24`. |
| `query` | string | yes | Search keywords, e.g. "iphone" |

**Response fields:** `query`, `total_results`, `returned_results`, `results`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/flipkart/products/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "iphone"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "query": "iphone",
  "total_results": 428,
  "returned_results": 24,
  "results": [
    {
      "product_id": "MOBHQV9YCUG4ZQZK",
      "listing_id": "LSTMOBHQV9YCUG4ZQZKUTWGGY",
      "title": "Apple iPhone 17 (Black, 256 GB)",
      "subtitle": null,
      "brand": "Apple",
      "url": "https://www.flipkart.com/apple-iphone-17-black-256-gb/p/itmc61b40459dd98?pid=MOBHQV9YCUG4ZQZK",
      "price": {
        "current_price": 89100,
        "original_price": 99900,
        "discount_percent": 10,
        "currency": "INR"
      },
      "rating": 4.6,
      "rating_count": 53085,
      "review_count": 3638,
      "image": "https://rukmini1.flixcart.com/image/832/832/xif0q/mobile/2/p/o/-original-imahqvad9pbyujab.jpeg?q=70",
      "key_specs": [
        "256 GB ROM",
        "16.0 cm (6.3 inch) Super Retina XDR Display",
        "48MP + 48MP | 18MP Front Camera",
        "A19 Chip, 6 Core Processor Processor"
      ],
      "category": "Handset",
      "in_stock": true,
      "flipkart_assured": true,
      "sponsored": false
    },
    {
      "product_id": "MOBHQV9YDG7CGRAM",
      "listing_id": "LSTMOBHQV9YDG7CGRAMOQWOKL",
      "title": "Apple iPhone 17 (Lavender, 256 GB)",
      "subtitle": null,
      "brand": "Apple",
      "url": "https://www.flipkart.com/apple-iphone-17-lavender-256-gb/p/itm5c650337c09ee?pid=MOBHQV9YDG7CGRAM",
      "price": {
        "current_price": 89100,
        "original_price": 99900,
        "discount_percent": 10,
        "currency": "INR"
      },
      "rating": 4.6,
      "rating_count": 53085,
      "review_count": 3638,
      "image": "https://rukmini1.flixcart.com/image/832/832/xif0q/mobile/0/a/f/-original-imahqvadmn9uydqz.jpeg?q=70",
      "key_specs": [
        "256 GB ROM",
        "16.0 cm (6.3 inch) Super Retina XDR Display",
        "48MP + 48MP | 18MP Front Camera",
        "A19 Chip, 6 Core Processor Processor"
      ],
      "category": "Handset",
      "in_stock": true,
      "flipkart_assured": true,
      "sponsored": false
    },
    {
      "product_id": "MOBHQV9YAZYYWY8A",
      "listing_id": "LSTMOBHQV9YAZYYWY8A6D2THC",
      "title": "Apple iPhone 17 (White, 256 GB)",
      "subtitle": null,
      "brand": "Apple",
      "url": "https://www.flipkart.com/apple-iphone-17-white-256-gb/p/itm68ad8410784c7?pid=MOBHQV9YAZYYWY8A",
      "price": {
        "current_price": 89100,
        "original_price": 99900,
        "discount_percent": 10,
        "currency": "INR"
      },
      "rating": 4.6,
      "rating_count": 53085,
      "review_count": 3638,
      "image": "https://rukmini1.flixcart.com/image/832/832/xif0q/mobile/q/x/x/-original-imahqvadj2sps3vz.jpeg?q=70",
      "key_specs": [
        "256 GB ROM",
        "16.0 cm (6.3 inch) Super Retina XDR Display",
        "48MP + 48MP | 18MP Front Camera",
        "A19 Chip, 6 Core Processor Processor"
      ],
      "category": "Handset",
      "in_stock": true,
      "flipkart_assured": true,
      "sponsored": false
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Flipkart Product Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
