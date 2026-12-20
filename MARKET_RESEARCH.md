# MARKET RESEARCH — Pinterest demand for ZOPAIR products

Research date: **2026-12-20**. Researcher: Instinct task agent, on behalf of ALY HUSSEIN ZOPAIR.
Budget: zero. Sources: Pinterest's public pages, Google's public autocomplete endpoint, and the live
listings of ZOPAIR's own products. No paid keyword tool, no ad library, no scraping of logged-in surfaces.

---

## 0. Method, and what it cannot tell us

**What was actually done**

1. **Query phrasing evidence.** Google's public autocomplete endpoint
   (`suggestqueries.google.com/complete/search`) was queried for 22 seed phrases. It returns the phrases
   people actually type, ordered by Google. This is free, public and reproducible.
2. **Pinterest supply evidence.** For each cluster, `site:pinterest.com` searches were run to record what
   content already exists on Pinterest: the titles, the account types (creator, shop, affiliate, blog) and
   the product form (template, printable, listicle, book link).
3. **Pinterest topic pages.** Pinterest's own `/ideas/<topic>/` pages were opened to confirm which topics
   Pinterest itself curates, and to read the "People also ask" block where it renders.
4. **Product-side truth.** The 16 live Gumroad listings and the storefront were checked for name, price and
   working link (all $39, all HTTP 200, 2026-12-20).
5. **Platform rules.** Pinterest's help and policy pages were read for the rules that constrain this plan
   (see `COMPLIANCE.md`).

**What it cannot tell us, stated plainly**

- **Pinterest does not publish search volume.** Pinterest Trends requires an interactive session and the
  public pages do not expose volume numbers. No volume figure appears anywhere in this repository, because
  none was measured. Any number claiming "X searches per month" for these terms would be invented.
- **Frequency of a Pin is not demand.** A topic can be flooded with Pins because it is cheap to produce
  content for it (printables, listicles), not because people buy. Supply density is recorded as
  *competition*, never as *demand*.
- **No purchase data exists** for these keywords. Pinterest shows saves and clicks to the account owner
  only, and ZOPAIR has no Pinterest account yet, so there is no first-party performance data at all.
- **Google autocomplete is a proxy for search phrasing, not Pinterest behaviour.** It is used for wording
  and intent, and it is labelled as such wherever it appears.

**Confidence scoring used below**

| Score | Meaning |
|---|---|
| 5 | Multiple independent signals agree, supply is thin or weak, and ZOPAIR already has a matching product |
| 4 | Strong phrasing evidence and a real gap, but no purchase signal yet |
| 3 | Real gap, weaker phrasing evidence, or a product that needs work before it fits |
| 2 | Plausible, but evidence is thin or the audience is unlikely to be on Pinterest |
| 1 | Speculative; do not build on it |

---

## 1. Opportunities

Each opportunity uses the owner's required fields. "Difficulty" is build/marketing effort, not technical
risk. "Revenue model" describes how money would actually arrive.

### O1 — Home-business money that stays on the machine (bookkeeping and profit)

- **Problem:** A home-business owner cannot tell whether the business made money. Sales come from Etsy,
  Shopify and cash; costs are mixed with household spending; accounting software costs a subscription and
  wants their bank login.
- **Audience:** A1, US-based home-business and side-hustle owners, mostly running a shop, crafts, or a
  service from home.
- **Keywords:** small business bookkeeping spreadsheet · small business spreadsheet for income and expenses ·
  profit tracker · home business budget · business expense tracker · bookkeeping template
- **Existing solutions:** Google Sheets and Excel bookkeeping templates sold on Etsy (Kindrd Planners and
  similar), Canva templates, "easy bookkeeping" printable packs, YouTube tutorials.
- **Gap:** Everything on offer is a *cloud spreadsheet you still have to fill in*. Nothing says "your data
  stays on your machine, no Google account, no subscription, one file". The two-ledger idea (household vs
  business, with owner draws as transfers) is not visible in the supply at all.
- **Product we could build:** already built — `Separate Ledgers: Budget & Profit Pack` and `Mizan`. No new
  build needed.
- **Difficulty:** low (product exists); marketing difficulty medium because the niche is crowded.
- **Revenue model:** $39 one-time sale on Gumroad.
- **Confidence:** **4** — strong phrasing evidence, an existing product, and a provable differentiator; the
  missing piece is purchase evidence, which only a live account can produce.
- **Evidence:** autocomplete for "small business spreadsheet", "bookkeeping for small business",
  "budget template" (2026-12-20); Pinterest supply listing in Appendix A, items A1-A8.

### O2 — Redacting personal data before sharing a document

- **Problem:** People must send documents containing emails, phone numbers, card patterns, IPs, keys or IDs
  to a client, a landlord, a support desk or an AI tool, and they know they should clean it first. Online
  redaction tools require uploading the very document they are trying to protect.
- **Audience:** A4, plus A2 and A3. Anyone who has been told "remove personal data before sending".
- **Keywords:** redact pdf · remove personal information from pdf · redact personal data · hide personal
  information in document · pdf redaction tool offline
- **Existing solutions:** Adobe Acrobat (paid), online redaction websites, "how to redact in Word"
  tutorials, enterprise DLP suites.
- **Gap:** The consumer middle is empty: no offline, no-upload, no-account option is being marketed on
  Pinterest. Pinterest's own results for "data privacy tools" are dominated by Pinterest's own help pages
  and enterprise vendor blogs (Appendix A, items D1-D8), which is the clearest content vacuum found in this
  research.
- **Product we could build:** already built — `Zopair Redact`.
- **Difficulty:** low build, low-medium marketing (technical topic, but the visual is easy: before/after).
- **Revenue model:** $39 one-time.
- **Confidence:** **5** — thin competition, strong problem, existing product, and the privacy angle is the
  product itself rather than a claim.
- **Evidence:** autocomplete "pdf redaction tool" (notably includes "offline" and "free download" variants);
  Appendix A items D1-D8.

### O3 — Invoice and purchase-order mismatches before payment

- **Problem:** Small businesses pay invoices that do not match the purchase order: wrong quantity, wrong
  price, wrong terms. It is caught late, or never.
- **Audience:** A3 and small-business owners who approve invoices themselves.
- **Keywords:** invoice vs purchase order · invoice matching · 3 way match · invoice audit checklist ·
  accounts payable checklist
- **Existing solutions:** accounting software modules (Xero, QuickBooks), AP-automation SaaS, Excel
  comparison templates, blog explainers.
- **Gap:** Every alternative is a subscription or an enterprise product. No cheap, local, one-file checker
  is marketed to small businesses.
- **Product we could build:** already built — `Zopair Match`.
- **Difficulty:** low build; marketing medium (buyers search in accounting vocabulary, not in tool
  vocabulary).
- **Revenue model:** $39 one-time.
- **Confidence:** **4** — clear gap, real pain, but the audience is smaller and more B2B than Pinterest's
  core.
- **Evidence:** Appendix A items F1-F4 (invoice templates dominate; no matching tool appears).

### O4 — Meeting notes that become action items

- **Problem:** Notes are taken, actions are lost. The follow-up is what actually matters and it is the part
  nobody does.
- **Audience:** A1, A2, A3; team leads and freelancers running client calls.
- **Keywords:** meeting notes template · action items template · meeting action tracker · meeting minutes
  template · how to take meeting notes
- **Existing solutions:** printable meeting-notes templates, Notion templates, Word and Google Docs
  templates, agenda templates.
- **Gap:** Supply is overwhelmingly *paper*: the templates help you write notes, not extract commitments.
  A tool that converts notes into owner/date/priority rows is a different job and is not visible in supply.
- **Product we could build:** already built — `Zopair Actions`.
- **Difficulty:** low build, low marketing.
- **Revenue model:** $39 one-time.
- **Confidence:** **3** — good gap and easy content, but this is the lowest-price-perceived-value product
  and may convert poorly at $39 without a strong demonstration.
- **Evidence:** Appendix A items E1-E8.

### O5 — Cloud spend that nobody is watching (small-team cost waste)

- **Problem:** A small team's cloud bill grows without anyone able to say which resources are idle, which
  are duplicated and what to switch off first.
- **Audience:** A3: the person who wears the ops hat in a 5-50 person company.
- **Keywords:** cloud cost optimization · reduce cloud costs · aws cost saving checklist · idle resources ·
  cloud waste
- **Existing solutions:** native cost explorers, third-party FinOps SaaS (paid), consultancy blog posts,
  job listings.
- **Gap:** All the content is either enterprise or a sales page for a paid platform. A local worksheet that
  a team can run and hand to a manager is not being offered on Pinterest.
- **Product we could build:** already built — `Zopair Idle`.
- **Difficulty:** low build; marketing hard on Pinterest (technical, low visual appeal, audience is small
  there).
- **Revenue model:** $39 one-time.
- **Confidence:** **2** — real problem, wrong channel fit. Keep it as a small board presence, not a focus.
- **Evidence:** autocomplete "cloud cost optimization" returns jobs, services, companies, consultants — a
  B2B services vocabulary, which is a signal that this is not a Pinterest search pattern.

### O6 — SaaS subscription sprawl

- **Problem:** A company pays for overlapping tools nobody remembers approving.
- **Audience:** A3, plus A1 (solopreneurs with a dozen subscriptions).
- **Keywords:** saas subscription audit · software subscription tracker · reduce software costs ·
  subscription inventory
- **Existing solutions:** expense-management SaaS, subscription-tracker printables, blog checklists.
- **Gap:** Trackers list subscriptions; nothing audits overlap and duplication in a structured way for a
  small team without a paid platform.
- **Product we could build:** already built — `Zopair Sprawl`.
- **Difficulty:** low build; marketing medium (the printable tracker is the visual competitor, which is an
  easy comparison to make in content).
- **Revenue model:** $39 one-time.
- **Confidence:** **3**.
- **Evidence:** Appendix A items D5-D8 and G1-G4.

### O7 — Offboarding and access revocation

- **Problem:** When someone leaves, accounts stay live. Nobody has the list.
- **Audience:** A3, small-team operations and IT generalists.
- **Keywords:** employee offboarding checklist · access revocation checklist · offboarding it checklist ·
  revoke access
- **Existing solutions:** HR-template packs, Notion and Word checklists, IT-glue blog posts.
- **Gap:** The supply is checklists on paper; the need is a structured tracker that records what was
  revoked and when. Also a compliance-evidence angle that no consumer template covers.
- **Product we could build:** already built — `Zopair Exit`.
- **Difficulty:** low build; marketing medium.
- **Revenue model:** $39 one-time.
- **Confidence:** **3**.
- **Evidence:** Appendix A items G1-G4; autocomplete "kubernetes security checklist" shows the same
  checklist-hungry buyer.

### O8 — Encryption of a file before sending it

- **Problem:** Sending a sensitive file by email or chat, with no idea who else can open it.
- **Audience:** A4, plus A1/A2 handling client documents.
- **Keywords:** encrypt files · password protect a file · send file securely · encrypt pdf
- **Existing solutions:** OS-level encryption instructions, 7-Zip tutorials, paid tools, browser extensions.
- **Gap:** The instructions exist; a single file that does the job offline without installation does not
  appear in supply.
- **Product we could build:** already built — `ZOPAIR Digital Shield`.
- **Difficulty:** low build; marketing medium (the honest limitation, that a shared key reopens the file,
  must be stated, which weakens a hard-sell angle but strengthens trust).
- **Revenue model:** $39 one-time.
- **Confidence:** **3** — good fit, but the honest limitation caps the promise, and that must not be hidden.
- **Evidence:** autocomplete "encrypt files" is dominated by OS-level phrasing (mac, iphone, windows,
  google drive), meaning most searchers want instructions, not a tool. That is a warning, recorded as such.

### O9 — A freelancer's admin, in one place

- **Problem:** A freelancer's business runs on five loose documents: invoice, proposal, onboarding, follow-up,
  offboarding.
- **Audience:** A2.
- **Keywords:** freelance invoice template · freelance business toolkit · client onboarding checklist ·
  freelancer contract template · freelance rates
- **Existing solutions:** a very large supply of invoice and proposal templates, mostly Google Docs and
  Canva, sold individually.
- **Gap:** Nobody bundles the admin *and* gives the freelancer a way to run it offline. There is also no
  credible content that says which admin actually protects money.
- **Product we could build:** a bundle does not exist yet. Candidate: a "Freelancer Admin Pack" (invoice
  tracker, client onboarding checklist, offboarding/access checklist, proposal-to-invoice handoff) built as
  single-file tools consistent with the rest of the catalogue. **Do not build without the owner's approval**;
  this is a research finding, not an approved product.
- **Difficulty:** medium (new product).
- **Revenue model:** $39 one-time, or a $59-79 bundle of existing tools.
- **Confidence:** **4** — the strongest *content* opportunity, and the supply evidence (invoice template
  abundance with no bundled tool) is solid.
- **Evidence:** Appendix A items B1-B8.

### O10 — "Digital income" content that is honest

- **Problem:** People searching for ways to earn online are flooded with "100 digital product ideas
  GUARANTEED to sell" content. They are confused, not helped, and increasingly sceptical.
- **Audience:** A1, people wanting extra income, at the beginning of the journey.
- **Keywords:** digital products to sell · side hustle ideas from home · passive income ideas ·
  make money from home · digital product ideas for beginners
- **Existing solutions:** listicles, Canva-template shops, PLR (private label rights) resellers, course
  sellers, "faceless" channel guides.
- **Gap:** Almost nothing on Pinterest says "here is what this actually takes, and here is a tool that does
  a piece of it". An honest voice in a dishonest niche is a durable position, and ZOPAIR already publishes a
  free page of 80 business ideas that can serve as the destination.
- **Product we could build:** no new product; this is a content strategy whose destination is the free ideas
  page and, one step later, the paid tools that make an idea executable.
- **Difficulty:** low to produce, hard to be believed (the niche has trained people to distrust it). The
  honesty constraint in `COMPLIANCE.md` is the asset here.
- **Revenue model:** indirect — free page collects attention, paid tools convert.
- **Confidence:** **4** for reach, **2** for direct revenue.
- **Evidence:** Appendix A items H1-H8; the phrase "GUARANTEED to Sell" appears in a top result, which is
  exactly the pattern this strategy refuses to copy.

### O11 — AI tools for small business, minus the subscription stack

- **Problem:** A small-business owner is told they need ten AI tools, each with a monthly fee, and cannot
  tell which do anything.
- **Audience:** A1 and A3.
- **Keywords:** ai tools for small business · ai automation for business · free ai tools for small business ·
  ai tools for business owners
- **Existing solutions:** affiliate listicles, review accounts (multiple Pinterest accounts are pure tool
  aggregators), vendor blogs.
- **Gap:** The entire visible supply is affiliate-driven. Content that shows a *working local* workflow, with
  no subscription, is absent. This is also where ZOPAIR's engineering credibility (offline tools, receipts,
  local execution) is a real differentiator rather than a slogan.
- **Product we could build:** no direct product among the 14; the nearest are the security and evidence
  tools, and AEGIS is out of scope. Treat as content-led authority building.
- **Difficulty:** low content cost; requires technical honesty.
- **Revenue model:** indirect (authority → product trust).
- **Confidence:** **3**.
- **Evidence:** Appendix A items C1-C8 (note the number of pure aggregator accounts).

### O12 — Offline and no-account productivity

- **Problem:** People are tired of tools that need an account, a sync and a subscription to write a list.
- **Audience:** A4 and A1.
- **Keywords:** offline productivity tools · productivity tools for busy professionals · no subscription
  apps · digital planner offline
- **Existing solutions:** printable planners (huge supply), app listicles, Notion templates.
- **Gap:** The "no account, no cloud" position is rare in supply and is literally ZOPAIR's product
  architecture.
- **Product we could build:** no single product; it is the umbrella message for the whole catalogue.
- **Difficulty:** low.
- **Revenue model:** indirect.
- **Confidence:** **3**.
- **Evidence:** Appendix A items I1-I8.

### O13 — Data pipelines that break quietly (schema drift)

- **Problem:** A column changes upstream and a downstream report or integration breaks days later.
- **Audience:** A3, data-adjacent small teams.
- **Keywords:** schema drift · schema change detection · data pipeline monitoring · breaking schema changes
- **Existing solutions:** paid observability platforms, blog posts, library docs.
- **Gap:** No local, cheap checker marketed to small teams.
- **Product we could build:** already built — `Zopair Drift`.
- **Difficulty:** low build; marketing hard on Pinterest (very technical, near-zero visual).
- **Revenue model:** $39 one-time.
- **Confidence:** **2** — build is done, channel fit is poor. One board, a handful of Pins, no more.
- **Evidence:** Appendix A items G1-G4 and autocomplete for "kubernetes security checklist" showing the
  technical-checklist vocabulary exists but is thin on Pinterest.

### O14 — Kubernetes and container security checks before deploy

- **Problem:** Teams deploy YAML that fails a security review, and find out after the review.
- **Audience:** A3.
- **Keywords:** kubernetes security checklist · kubernetes hardening checklist · k8s security best practices ·
  yaml security lint
- **Existing solutions:** book links, vendor blogs, GitHub repos, consultancy content.
- **Gap:** Pinterest supply is book covers and blog links; nothing offers a local linter a team can run.
- **Product we could build:** already built — `Zopair Manifest`.
- **Difficulty:** low build; marketing hard (technical audience is small on Pinterest).
- **Revenue model:** $39 one-time.
- **Confidence:** **2**.
- **Evidence:** Appendix A items J1-J8.

---

## 2. What keeps appearing (product patterns in this market)

1. **Spreadsheet templates sold one by one** (bookkeeping, budget, invoice, CRM). The dominant commercial
   form in every money-related cluster.
2. **Printable planners** (daily, ADHD, time-blocking, meeting notes). Enormous supply, low price, no tool.
3. **Canva template packs**, often resold as PLR, which drives prices toward zero and floods search.
4. **Affiliate listicles** in every AI and software cluster, with the tool name in the Pin title.
5. **Book covers and blog links** in the engineering clusters; almost no usable artefacts.
6. **Course and "faceless channel" marketing** in the income cluster, with income claims in the titles.

## 3. Gaps nothing covers well

| Gap | Why it persists | Which product answers it |
|---|---|---|
| Offline, no-upload, no-account tools | Everyone monetises subscriptions; a one-time file has no recurring revenue, so nobody markets it | Digital Shield, Redact, Separate Ledgers, Mizan |
| Household vs business money separation | Accounting products assume a business entity | Separate Ledgers |
| Verification instead of creation (matching, checking, auditing) | Template sellers sell blank forms | Match, Dupe, Idle, Sprawl, Manifest |
| Structured output from unstructured input | Printables assume you will write it yourself | Actions, Redact |
| Honest economics of selling digital products | Dishonest content converts better short-term | Content strategy O10 |

## 4. What this means for the first 30 Pins

Focus the first month on **O1, O2, O4, O9, O10**: the strongest combination of phrasing evidence, thin
competition, and a product that already exists. Keep O5, O13, O14 at low volume (one or two Pins each) as
credibility content, not as a traffic bet. O9 and O10 are content investments that will only pay through
products the owner approves later.

---

## Appendix A — Evidence recorded

Every item below was observed on 2026-12-20 through the URLs shown. Titles are reproduced as found, because
they are the evidence of what the competing content looks like.

**A. Bookkeeping / budget supply**
- A1 `https://www.pinterest.com/pin/monthly-cashflow-template-dashboard-small-business-excel-and-google-sheets--155303888280916012/` — "Monthly Cashflow Template & Dashboard: Small Business Excel and Google Sheets"
- A2 `https://nz.pinterest.com/pin/small-business-bookkeeping-template-google-sheets-bookkeeping-spreadsheet-business-expense-tracker-sales-tracker-accounting-template-income-etsy-video-video--903464375238752189/` — Google Sheets bookkeeping template sold on Etsy
- A3 `https://uk.pinterest.com/pin/ultimate-small-business-bookkeeping-spreadsheet-for-google-etsy-australia--839710293045516239/` — "Kindrd Planners" bookkeeping spreadsheet
- A4 `https://uk.pinterest.com/pin/easy-bookkeeping-spreadsheet-for-small-business-template-income-and-expense-tracker-profit-and-loss-accounting-google-sheets-sales-tax-etsy-in-2024--970807263418190118/` — income/expense tracker, Google Sheets
- A5 `https://www.pinterest.com/ideas/business-accounting-templates/938039030269/` — Pinterest's own curated topic page exists (a supply signal, not a demand figure)
- A6 `https://www.pinterest.com/pin/small-business-bookkeeping-spreadsheet-google-sheets-income-and-expense-tracker-simple-bookkeeping-template-etsy-video-video--903464375236204755/` — video Pin, same seller
- A7 `https://uk.pinterest.com/pin/small-business-spreadsheet-template-easy-book-keeping-etsy-in-2024--815573814668591550/` — "Easy Book Keeping"
- A8 `https://in.pinterest.com/pin/1072067886300742965/` — "Sales Vs. Expenditure Tracker Template ... Google Sheets"

**B. Freelance admin supply**
- B1 `https://in.pinterest.com/pin/freelance-invoice-templates--58476495157118705/` — "Freelance Hourly Invoice Template in Word (Simple)"
- B2 `https://in.pinterest.com/pin/791859547015703630/` — "Freelance Invoice Template Google Docs"
- B3 `https://in.pinterest.com/pin/969822101009765253/` — duplicate of B2 in another account
- B4 `https://no.pinterest.com/pin/815573814676981564/` — "Invoice Template for Figma - Small business"
- B5 `https://uk.pinterest.com/pin/448811919109643070/` — "Consulting Invoice Template: 20+ Templates for Consultants and Service Providers"
- B6 `https://www.pinterest.com/ideas/freelance-invoice/953013905528/` — Pinterest topic page for freelance invoices
- B7 `https://in.pinterest.com/pin/984740274743260837/` — "Billable Hours Invoice Template"
- B8 `https://in.pinterest.com/pin/4606971426335542272/` — "Billable Hours Project Tracker and Invoice Google Sheet and Excel Template"

**C. AI tools supply**
- C1 `https://www.pinterest.com/actualiticom/` — profile, AI tools reviews
- C2 `https://www.pinterest.com/solostackaihq/` — profile, "Solo Stack AI"
- C3 `https://www.pinterest.com/allinoneaitool/` — profile, "All in One AI Tools"
- C4 `https://www.pinterest.com/aitools_aoc/` — profile, "AOC AI Tools"
- C5 `https://www.pinterest.com/foundermicrosaas/` — profile, "There Is AI Tool For That"
- C6 `https://in.pinterest.com/owaisrajaa/ai-tools-reviews-alternatives-and-tutorials/` — board, AI tools reviews
- C7 `https://www.pinterest.com/vettedbygem/ai-automation-tools-zapier-workflow-apps/` — board, automation tools
- C8 `https://www.pinterest.com/promptsandtools/ai-tools-reviews/` — board, AI tools and reviews

**D. Privacy supply (the thinnest cluster found)**
- D1 `https://help.pinterest.com/en/article/your-privacy-and-data-settings` — Pinterest's own help page
- D2 `https://help.pinterest.com/en/article/personalization-and-data` — Pinterest's own help page
- D3 `https://help.pinterest.com/en/article/update-your-search-privacy` — Pinterest's own help page
- D4 `https://business.pinterest.com/blog/pinterest-liveramp-pilot-data-clean-room/` — enterprise blog
- D5 `https://business.pinterest.com/blog/ad-privacy-on-pinterest/` — enterprise blog
- D6 `https://business.pinterest.com/blog/cookies-crumble-pinterest-api-for-conversions/` — enterprise blog
- D7 `https://www.pinterest.com/getabine/` — profile, privacy-tool vendor
- D8 `https://in.pinterest.com/pin/532058143452374945/` — Ghostery privacy browser article

**E. Meeting notes supply**
- E1 `https://www.pinterest.com/pin/meeting-action-points-template--779193173054860419/` — "Meeting Action Points Template"
- E2 `https://se.pinterest.com/pin/529313762475612098/` — "Free Meeting Notes Templates"
- E3 `https://www.pinterest.com/pin/318137161192332476/` — "Production Meeting Notes Template"
- E4 `https://www.pinterest.com/tapandink/work-planner-meeting-notes-to-do/` — board, meeting notes
- E5 `https://jp.pinterest.com/pin/106116134975369081/` — "How to Take Better Meeting Notes with a Printable Template"
- E6 `https://at.pinterest.com/pin/738238563954208220/` — "Supernote Meeting Notes Template"
- E7 `https://www.pinterest.com/pin/852095191989691058/` — "Level 10 Meeting Agenda Template"
- E8 `https://in.pinterest.com/pin/575123814922486380/` — "Action Item Tracker Template"

**F. Invoice matching supply**
- F1 `https://in.pinterest.com/pin/815573814676981564/` — invoice template (creation, not matching)
- F2 `https://in.pinterest.com/pin/58476495157118705/` — hourly invoice template
- F3 `https://uk.pinterest.com/pin/448811919109643070/` — consulting invoice templates
- F4 `https://in.pinterest.com/pin/984740274743260837/` — billable hours invoice template

**G. Engineering / ops supply**
- G1 `https://in.pinterest.com/pin/1086141635116466113/` — Kubernetes security book
- G2 `https://uk.pinterest.com/pin/708894797619157707/` — DevSecOps platform blog article
- G3 `https://in.pinterest.com/pin/969751732261556870/` — "Expert-curated AWS Security Audit Checklist"
- G4 `https://www.pinterest.com/cmhumayun87/kubernetes/` — board, Kubernetes links

**H. Digital income supply**
- H1 `https://www.pinterest.com/pin/23362491814648733/` — "30+ Faceless Digital Product Ideas That Can Generate Passive Income"
- H2 `https://www.pinterest.com/pin/50-digital-products-ideas-to-sell-with-canva--3377768467464788/` — Canva product ideas
- H3 `https://www.pinterest.com/pin/530298924892679470/` — "100 Digital Product Ideas GUARANTEED to Sell on Etsy" (the misleading pattern this strategy refuses)
- H4 `https://in.pinterest.com/digitalguideslab/digital-products-that-sell/` — board
- H5 `https://uk.pinterest.com/pin/781937554046702055/` — "28 Digital Products You Can Sell to Make Money Online"
- H6 `https://id.pinterest.com/pin/1009580441457109541/` — "25 FREE Digital Product Ideas + Your First PLR Product"
- H7 `https://www.pinterest.com/beaconbuzzhub/side-hustle-ideas-for-beginners/` — board
- H8 `https://in.pinterest.com/1086563847630025479/` — "53 Side Hustles You Can Start Today"

**I. Productivity supply**
- I1 `https://in.pinterest.com/pin/804103708493737981/` — "Getting Things Done & Staying Organized - Printable Planner"
- I2 `https://www.pinterest.com/spring_aurora/adhd-planner/` — board
- I3 `https://www.pinterest.com/pin/263882859404668942/` — free printable daily planner
- I4 `https://uk.pinterest.com/pin/857372847826731751/` — time-blocking printable
- I5 `https://www.pinterest.com/pin/328481366582937242/` — free printable daily planner templates
- I6 `https://www.pinterest.com/papertraildesig/planners/` — board, 900+ planner ideas
- I7 `https://www.pinterest.com/everyohdesign/weekly-planner/` — board
- I8 `https://www.pinterest.com/ideas/productivity-tools-for-busy-professionals/942710243200/` — Pinterest topic page

**J. Kubernetes / DevOps supply**
- J1-J4 as G1-G4 above, plus
- J5 `https://dk.pinterest.com/pin/1091771134652970587/` — secrets management comparison
- J6 `https://se.pinterest.com/pin/445504588136874621/` — Kubernetes identity management
- J7 `https://uk.pinterest.com/pin/771452611160110422/` — Node.js security practices
- J8 `https://in.pinterest.com/pin/957859414472412435/` — Azure Policy release note

**K. Business planning supply**
- K1 `https://es.pinterest.com/pin/759841768406450752/` — "31+ Sample Business Plan Templates"
- K2 `https://in.pinterest.com/pin/931048922942550743/` — "Investor Ready Business Plan"
- K3 `https://uk.pinterest.com/pin/606508274789728643/` — Growthink template
- K4 `https://in.pinterest.com/pin/155303888058443921/` — auto-repair business plan bundle
- K5 `https://www.pinterest.com/ideas/one-page-business-plan-template/941627337383/` — Pinterest topic page; its "People also ask" block listed "How to start a successful business tips", "How to start a little business", "How to run business", "How to launch a business", "How to start a business questions"

**L. Query phrasing (Google autocomplete, 2026-12-20)**
Recorded verbatim in `KEYWORDS.md`, section "Observed query phrasings". Seeds used: digital products to sell;
digital products ideas; ai tools for small business; ai automation for business; freelance invoice template;
small business spreadsheet; budget template; excel template for small business; notion template; data privacy
tools; productivity planner; side hustle ideas; passive income ideas; business plan template; meeting notes
template; cloud cost optimization; kubernetes security checklist; pdf redaction tool; encrypt files;
bookkeeping for small business; notion crm template; ai tools for freelancers.

**M. Platform rules**
- `https://help.pinterest.com/en/business/article/claim-your-website`
- `https://policy.pinterest.com/en/community-guidelines`
- `https://policy.pinterest.com/en/terms-of-service`
- `https://policy.pinterest.com/en/commercial-and-branded-content-guidelines`
