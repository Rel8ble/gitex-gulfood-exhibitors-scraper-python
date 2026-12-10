# GITEX and Gulfood exhibitor list scraper (Python): GITEX Global, GITEX Europe, Gulfood exhibitors as JSON / CSV

Get the exhibitor list of GITEX Global, GITEX Europe, GITEX Asia, GITEX Africa, GITEX Nigeria, Gulfood or Gulfood Manufacturing as clean rows with company name, country, stand, hall, sectors, website, LinkedIn, products and brands, using Python and the [GITEX & Gulfood Exhibitor List Scraper](https://apify.com/rel8ble/gitex-gulfood-exhibitors-scraper) on Apify. No browser, no login.

> Disclosure: I built this actor; it is a paid tool on Apify (new Apify accounts get free monthly credit to try it).

## Quick start

```bash
pip install -r requirements.txt
export APIFY_TOKEN=<YOUR_APIFY_TOKEN>
python example.py gitex-global --sectors "Artificial Intelligence" --limit 100
python example.py gulfood --countries Italy Spain --limit 0
python example.py --from-json sample.json      # offline demo on 5 real rows
```

## Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("rel8ble/gitex-gulfood-exhibitors-scraper").call(run_input={
    "shows": ["gitex-global"],
    "sectors": ["Artificial Intelligence"],
    "countries": ["India", "United Arab Emirates"],
    "includeDetails": True,           # website, socials, products, brands
    "maxResultsPerShow": 100,         # 0 = the whole list
})
for e in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(e["stand"], "|", e["companyName"], "|", e["country"], "|", e.get("website"))
```

## Node

```javascript
import { ApifyClient } from "apify-client";
const client = new ApifyClient({ token: "<YOUR_APIFY_TOKEN>" });
const run = await client.actor("rel8ble/gitex-gulfood-exhibitors-scraper").call({
    shows: ["gulfood"], searchTerm: "dairy", maxResultsPerShow: 0,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items.length, "exhibitors");
```

## Input

| field | what it does |
|---|---|
| `shows` | `gitex-global`, `gitex-europe`, `gitex-asia`, `gitex-africa`, `gitex-nigeria`, `gulfood`, `gulfood-manufacturing` (current edition found automatically), or an exhibitor list URL from the same directory platform |
| `searchTerm` | sent to the show's own exhibitor search, e.g. `cyber`, `dairy`, `packaging` |
| `countries` | keep exhibitors whose country contains any of these words |
| `sectors` | keep exhibitors listed in a sector containing any of these words |
| `keywords` | match on name, description start or sectors |
| `requireWebsite` | drop exhibitors that list no website |
| `includeDetails` | open each profile for website, full description, socials, products and brands (default on) |
| `maxResultsPerShow` | rows per show, default 10, `0` = everything (Gulfood is about 6,700 exhibitors) |

## Output (one real row, GITEX Global 2026, trimmed)

```json
{
  "show": "GITEX Global",
  "showTitle": "Gitex Global 2026",
  "showCity": "Dubai",
  "companyName": "1Confirmed (WhatsApp Business Automations",
  "country": "Morocco",
  "stand": "H33-C40",
  "hall": "N33",
  "sectors": [
    "Media, Marketing & Advertising Tech",
    "Future Mobility & Transportation",
    "Artificial Intelligence"
  ],
  "description": "1Confirmed is a comprehensive WhatsApp Business automation platform designed to help businesses optimize customer communication, generate leads and accelerate sales growth.",
  "website": "https://1confirmed.com/",
  "websiteDomain": "1confirmed.com",
  "linkedin": "https://www.linkedin.com/company/106019178/",
  "products": [],
  "brands": [],
  "profileUrl": "https://exhibitors.gitex.com/gitex-global-2026/Exhibitor/ExbDetails/NjI2ODY=/1confirmed-whatsapp-business-automations"
}
```

Full field list: show, showTitle, edition, showCity, exhibitorListUrl, exhibitorId, companyName, country, stand, hall, sectors, description, website, websiteDomain, linkedin, facebook, instagram, twitter, youtube, tiktok, products, productCategories, brands, logoUrl, profileUrl, standMapUrl, scrapedAt.

## Ideas

- Pre-show outreach: every exhibitor in your sector with stand numbers, before the doors open.
- Distributor hunting: foreign food brands at Gulfood that have no partner in your country yet.
- Competitor mapping: who is exhibiting in "Cyber security" or "Artificial Intelligence" this year, and what they list as products.
- CRM enrichment: `websiteDomain` joins straight onto your existing account list.

## Price and limits

- $0.90 per 1,000 exhibitor rows (pay per result, no start fee). Failed requests are not charged.
- Company-level data only: the directories publish company profiles, and that is all this collects.
- The directories answer slowly; a full Gulfood list with details takes a while, so start with a sector or country filter.

## More trade-fair scrapers

- [Messe Frankfurt exhibitors](https://github.com/Rel8ble/messe-frankfurt-exhibitors-scraper-python)
- [Messe Duesseldorf exhibitors](https://github.com/Rel8ble/messe-duesseldorf-exhibitors-scraper-python)
- [Koelnmesse exhibitors](https://github.com/Rel8ble/koelnmesse-exhibitors-scraper-python)
- All actors: [apify.com/rel8ble](https://apify.com/rel8ble)

Need a custom scraper or a ready dataset? Hire me on Fiverr: https://www.fiverr.com/rel8ble

MIT licensed example code.
