# ANALYTICS — what we measure, and what we refuse to call a sale

Owner: ALY HUSSEIN ZOPAIR. Created 2026-12-20.

The rule this file exists to enforce: **impressions are not interest, interest is not a visit, a visit is not
a sale, and a sale is the only revenue.** They are recorded on separate lines and never added together or
described as one another.

---

## 1. The five layers

| Layer | Metric | Where it comes from | What it can tell you | What it cannot |
|---|---|---|---|---|
| **Reach** | Impressions | Pinterest Analytics, per Pin and account | Whether Pinterest showed the Pin at all | Whether anyone cared |
| **Interest** | Saves, close-ups | Pinterest Analytics | Whether the image promised something worth keeping | Whether anyone clicked or bought |
| **Visits** | Outbound clicks, click rate (outbound clicks / impressions) | Pinterest Analytics | Whether the promise survived the click | Whether the landing page kept them |
| **Conversion** | Store visits, product views, sales count | Gumroad analytics and payouts | Whether the destination converts | Which Pin caused it, exactly |
| **Revenue** | Net revenue in USD | Gumroad payouts only | What actually arrived after fees | Anything about Pinterest's share of it |

**Attribution honesty:** Pinterest tells you outbound clicks. Gumroad tells you views and sales. There is no
reliable per-Pin attribution across the two without UTM tagging, and Pinterest's own outbound links strip
parameters on some surfaces. So per-Pin *sales* are recorded only when a buyer's path is actually visible
(for example a Gumroad "referrer" that names Pinterest). Otherwise the sale is recorded at account level and
the Pin is marked `unattributed`. Never guess which Pin sold something.

## 2. The register

`analytics/register.csv` is the single source of truth. One row per Pin, created when the Pin is planned and
completed when it is published.

| Column | Meaning | Rules |
|---|---|---|
| `pin_id` | P01…P30 | Unique, never reused |
| `board_id` / `board_name` | B1…B10 and the board title | Must match `BOARDS.md` |
| `content_type` | problem / explainer / comparison / list / guide / product_offer / use_case | Must match the Pin file |
| `publish_date` | YYYY-MM-DD | Empty until published |
| `pin_url` | The Pinterest Pin URL | Empty until published; must be a real URL when filled |
| `primary_keyword` | The phrase the Pin targets | From `KEYWORDS.md` |
| `destination` | The exact link used | Must be a live URL from `PRODUCT_MAPPING.md` |
| `impressions` | Pinterest impressions | Integer ≥ 0, blank until measured |
| `saves` | Pinterest saves | Integer ≥ 0 |
| `outbound_clicks` | Pinterest outbound clicks | Integer ≥ 0, never greater than impressions |
| `store_visits` | Gumroad views attributed to the window | Integer ≥ 0 or blank |
| `sales` | Gumroad sales count | Integer ≥ 0, blank if unknown |
| `revenue_usd` | Net revenue | Decimal ≥ 0, blank if unknown |
| `attribution` | `pin` / `account` / `unattributed` | How the sale was linked to this Pin |
| `status` | planned / published / paused / retired | Only `published` rows may carry metrics |
| `notes` | Free text | Why a Pin was changed, retired, or repinned |

Blank is not zero. A blank cell means "not measured yet"; a zero means "measured, and it was zero". The
checker enforces that distinction because collapsing it is how false conclusions start.

## 3. Checking the register

```
python3 scripts/register_check.py analytics/register.csv
python3 scripts/register_check.py analytics/register.csv --summary
python3 scripts/register_check.py --selftest
```

The checker validates the field contract (columns, allowed values, numeric sanity, `outbound_clicks ≤
impressions`, revenue only with sales, metrics only on published rows) and prints a summary that computes
click rate **only** where impressions are non-zero. It never sums reach and revenue into one "performance"
figure.

## 4. Cadence

**Weekly, 10 minutes (numbers only, no decisions):** update impressions, saves, outbound clicks for every
published Pin from Pinterest Analytics. Update Gumroad views and sales for the same window. Do not interpret
anything.

**Monthly, 45 minutes (decisions):** run the checker with `--summary`, then apply the decision rules below and
write the outcome into `AUTOMATION.md`'s monthly log and `CHANGELOG.md`.

| Observation | Decision |
|---|---|
| Pin has ≥ 500 impressions and 0 outbound clicks after 30 days | Rewrite title and first description line; keep the image |
| Pin has < 100 impressions after 30 days | Wrong board or wrong keyword; move it or retire it |
| Board average < 100 impressions per Pin after 30 days | Rewrite the board description; stop adding to that board |
| High saves, low clicks across the account | Content is decorative, not useful; shift toward product screenshots and specific outcomes |
| Clicks but no store visits | Check the destination link resolves and the promise matches the page |
| Store visits but no sales over 60 days | Product page problem, not a Pinterest problem: stop sending Pins there and fix the page |
| Sales with no attributable Pin | Record at account level, mark `unattributed`; do not credit a Pin by guesswork |

## 5. What is never written in a report

- "X impressions means X potential customers."
- "Saves show demand."
- Any revenue figure that is not from Gumroad payouts.
- Any conversion rate computed from mixed windows (for example clicks in one month against sales in another).
- Any comparison to another account's performance, since only our own numbers are visible.

## 6. Baseline

There is no baseline. No Pinterest account exists, so every metric in the register is blank by definition.
The first real numbers will be whatever the first published Pin produces, and the register will show them
without a forecast next to them.
