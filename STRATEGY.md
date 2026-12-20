# STRATEGY — ZOPAIR on Pinterest

Owner: ALY HUSSEIN ZOPAIR. Research date for everything factual in this file: 2026-12-20.

## 1. Positioning

> ZOPAIR makes single-file, offline-first business tools. You own the file, nothing is uploaded, there is no
> account and no subscription. Pay once, run it on your own machine.

That sentence is the whole strategy. Every other product on Pinterest in these categories is a cloud
spreadsheet, a template you still have to fill in, or an affiliate listicle. The differentiator is not
"better template"; it is **ownership and privacy**: the file is yours, the data never leaves the machine,
and there is nothing to cancel.

This positioning is provable from the listings themselves (single HTML file, offline, no account) rather
than being a marketing claim, which is what makes it usable in `COMPLIANCE.md` terms.

## 2. Audiences

| # | Audience | What they search for | What they actually need |
|---|---|---|---|
| A1 | Home-business owner / side-hustler in the US | bookkeeping spreadsheet, small business budget, profit tracker | To know whether they made money, without buying accounting software |
| A2 | Freelancer / solo consultant | invoice template, freelance business, client onboarding | To stop losing money and time on admin |
| A3 | Small-team operator (ops, dev, compliance) | kubernetes checklist, cloud cost, offboarding checklist, redact PDF | A defensible artefact they can run locally |
| A4 | Privacy-aware professional | encrypt file, redact personal data, offline tools | Tools that do not require uploading the document |

A1 and A2 are the volume audiences and the ones Pinterest serves best. A3 and A4 are smaller but have far
less competition and match the higher-priced, more technical products.

## 3. Why Pinterest for these products

- Pins keep surfacing for months; a search-driven Pin does not die after 48 hours.
- The search intent is already commercial-adjacent: people search "small business bookkeeping spreadsheet",
  not "what is bookkeeping". They are looking for a thing to use.
- Templates and tools are native to the platform; the visual format (a screenshot of a working tool) fits.
- Competitor supply in these niches is mostly recycled templates and affiliate listicles (see
  `MARKET_RESEARCH.md`), so a real product with a real screenshot stands out.

What Pinterest is **not** good for here: developer tools with no visual output, and anything requiring a
long technical explanation. Those get a board and a small share of Pins, not the focus.

## 4. Funnel

| Stage | Content type | Destination | Success signal |
|---|---|---|---|
| Discovery | problem statements, checklists, "how to" guides | storefront hub or a free page | impressions, saves |
| Interest | short explainers, comparisons ("spreadsheet vs. tool") | storefront hub | outbound clicks |
| Consideration | product Pin with a real screenshot | product Gumroad page | outbound clicks, store visits |
| Purchase | product Pin with the specific promise | product Gumroad page | Gumroad sales |

Content mix for the first 30 Pins: 70% value, 30% product. A board that is only adverts gets no reach, and
a board that is only inspiration gets no sales. The ratio is enforced in `CONTENT_CALENDAR.md`.

## 5. Business account plan (READY FOR OWNER ACTION)

Nothing in this section has been created. Creating a Pinterest account needs the owner's own login and,
in practice, phone or email verification, so it is his step. Every field is prepared below.

### 5.1 Handle

`zopair` is **taken**: `https://www.pinterest.com/zopair/` resolves to an unrelated account with boards
named "Drake" and "Kudo", last active about 6 years ago (checked 2026-12-20). Do not attempt to use it.

Preferred, in order:
1. `zopairhq`
2. `zopairtools`
3. `zopairdigital`
4. `alyzopair`

Availability of 1 to 4 could not be verified without the signup form; Pinterest's signup screen shows it
instantly. Use the first one that is free.

### 5.2 Identity fields

| Field | Value to enter |
|---|---|
| Account type | Business |
| Display name | ZOPAIR |
| Handle | first available from 5.1 |
| Website (primary link) | `https://zopair.github.io/zopair-storefront/` |
| Country / language | United States / English |
| Profile photo | Square 400x400 PNG: ZOPAIR wordmark on ink `#16232B`, cream text `#F5F1E8`, no photo of a person, no third-party logo |
| Cover | 1600x900 PNG: the positioning line on ink background, one product screenshot strip, no stock imagery |
| Contact email | the dedicated work address already used for these products |

### 5.3 Commercial description (use verbatim, 480 characters)

> ZOPAIR makes single-file, offline-first business tools for small businesses, freelancers and small teams:
> bookkeeping and profit, invoice checking, privacy and redaction, offboarding and cloud cost. You buy the
> file once, run it on your own machine, and nothing is uploaded. No account, no subscription. Built and
> owned by Aly Hussein Zopair.

### 5.4 Core keywords for the profile

digital products for small business · offline business tools · small business bookkeeping template ·
freelancer business toolkit · data privacy tools · productivity templates · business templates and systems ·
cloud cost tools · AI tools and automation

### 5.5 Linking and site verification

What Pinterest's own help says (checked 2026-12-20,
`https://help.pinterest.com/en/business/article/claim-your-website`):

- You must own the domain, subdomain **or subpath**, and be able to edit the site source code.
- Marketplaces such as Etsy, eBay and Amazon **cannot** be claimed.
- A site can be claimed by only one Pinterest account.
- Four methods: Google Merchant Center connection, HTML tag, HTML file, or TXT record.

Consequences for ZOPAIR, in order of preference:

1. **Claim `zopair.github.io/zopair-storefront/`** (a subpath he controls, source in
   `zopair/zopair-storefront`). Use the **HTML file** method: add the verification file Pinterest gives you
   at the repository root. This is the cleanest option because the storefront is the destination most Pins
   point to.
2. **Do not attempt to claim the Gumroad store.** It is a marketplace host and fails the ownership rule.
3. **Do not claim the Shopify store.** It is a password-protected development store with no public URL.
4. Keep the profile website field on the storefront even before claiming; claiming only adds attribution
   and analytics, it is not required to publish.

This step needs the account to exist first (the token is issued inside Pinterest), so it is an owner action
that follows account creation.

### 5.6 Rich Pins

Do not plan on Rich Pins for v1. They require validation against a live page and add a second failure point
before any content exists. Revisit after 60 days if outbound clicks justify it.

## 6. Board architecture

Ten boards, named by the owner, one per problem space rather than one per product (see `BOARDS.md`). The
reason for problem-named boards: people save a Pin to a board that describes their problem, and a board
named after a product only ever gets the product's own Pins.

Every board description carries its keyword set, because Pinterest reads board descriptions as context for
what belongs there.

## 7. 90-day plan

| Window | Focus | Output |
|---|---|---|
| Days 1-7 | Owner: account, profile, 10 boards, website claim attempt | live profile |
| Days 1-14 | Produce images for Pins 01-15; publish 3 to 5 a day | 15 Pins live |
| Days 15-30 | Publish Pins 16-30; start the register | 30 Pins live |
| Days 31-45 | Read the first real numbers; rewrite the 5 weakest titles/descriptions | revision pass 1 |
| Days 46-60 | Add 10 new Pins from the best-performing cluster only | 40 Pins live |
| Days 61-90 | Second revision pass; decide which board earns the next 20 Pins | 60 Pins live, one decision |

Publishing volume stays at human pace. There is no bulk upload, no scheduler outside Pinterest's own, and
no API automation in this plan.

## 8. Decision thresholds (not promises)

These are rules for deciding, not forecasts. No conversion rate is assumed anywhere in this repository.

- A Pin with **zero outbound clicks after 30 days and at least 500 impressions** gets its title and first
  line of description rewritten before it is judged.
- A board where **no Pin reaches 100 impressions in 30 days** is the wrong board for that content; move the
  Pins, do not delete them.
- A product page that receives **store visits but no sales over 60 days** is a product-page problem, not a
  Pinterest problem; stop sending Pins to it and fix the page first.
- If **saves are high and clicks are low across the account**, the content is inspiration rather than
  utility: shift the mix toward product screenshots and specific outcomes.

## 9. Risks and how they are handled

| Risk | Handling |
|---|---|
| Misleading-claims culture of the "digital income" niche | Content rules in `COMPLIANCE.md`: no income promises, no "guaranteed", no invented numbers |
| Image copyright | Every Pin is an original design; no stock, no screenshots of other people's products |
| Account restriction from automation | Manual publishing only, human pace, no scraping, no third-party tools |
| AEGIS being pulled into marketing | AEGIS and its two Gumroad listings are excluded from every file in this repo |
| Traffic without sales | The register keeps visits and revenue separate so the gap is visible, not hidden |
