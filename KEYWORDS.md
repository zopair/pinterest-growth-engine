# KEYWORDS — evidence, map and usage rules

Compiled 2026-12-20. Owner: ALY HUSSEIN ZOPAIR.

**Read this first:** Pinterest does not publish search volume. This file therefore contains **no volume
numbers and no "difficulty scores" pretending to be data**. It contains (a) the exact phrasings people use,
observed from Google's public autocomplete on the date shown, (b) what already exists on Pinterest for each
cluster, and (c) the keyword set each Pin and board should use. Every judgement is labelled as a judgement.

---

## 1. Observed query phrasings (Google autocomplete, 2026-12-20)

These are the strings Google returned, in its own order, for each seed. They are the evidence behind the
keyword choices below. Reproduce with:
`https://suggestqueries.google.com/complete/search?client=firefox&q=<phrase>`

| Seed | Top returned phrasings (Google's order) |
|---|---|
| digital products to sell | on etsy · online · on amazon · on shopify · for beginners · reddit · canva · 2026 · ideas |
| digital products ideas | to sell · for beginners · to make money · to sell on etsy · 2026 · for students · reddit · for etsy · pdf |
| ai tools for small business | for small business owners · marketing · 2025 · automation · accounting · efficiency · 2026 · reddit · free ai tools for small business |
| ai automation for business | course · transformation · owners · growth · reddit · analyst · for sale · for small businesses |
| freelance invoice template | google docs · free · google sheets · uk · malaysia · word · india · germany · excel |
| small business spreadsheet | for income and expenses excel · for income and expenses · template free · (plain) · google sheets · excel free download · google sheets free · free · australia |
| budget template | google sheets · free · excel · google sheets free · free printable · excel free · printable · google docs · sheets |
| excel template for small business | accounting · income and expenses · bookkeeping · (plain) · inventory · sales · expenses · startup · taxes · free download |
| notion template | free · for college students · aesthetic · aesthetic free · for students · school · etsy · reddit · for life organization |
| data privacy tools | list · in india · gartner · data security tools · data protection tools · data security tools list · data protection tools and platforms |
| productivity planner | intelligent change · papier · 2027 · pdf · app · for adhd · target · near me · grace beverley |
| side hustle ideas | from home · to make money · reddit · to make extra money · for women · for college students · from home reddit · for stay at home moms · for men |
| passive income ideas | 2026 · for young adults · that actually work · reddit · 2026 for beginners · 2027 · for women · to make money |
| business plan template | for small business · google docs · free download pdf · word · for small businesses free · pdf · for startup · examples · for restaurant |
| meeting notes template | word · google docs · free · onenote · excel · pdf · printable · notion · remarkable |
| cloud cost optimization | tools · jobs · strategies · services · companies · best practices · consultant · platform · aws |
| kubernetes security checklist | github · hardening checklist · best practices checklist · security checklist example |
| pdf redaction tool | free · free download · mac · online · online free · adobe · **offline** · reddit · download |
| encrypt files | with efs · on mac · on iphone · on windows · windows 11 · on google drive · **to send via email** · meaning · linux |
| bookkeeping for small business | free · owners · course · near me · ufv · philippines · **template** · south africa · australia |
| notion crm template | free · reddit · example · personal crm template · best notion crm templates · sales crm template · client crm template · agency crm template |
| ai tools for freelancers | (no suggestions returned on this call; retry on the next research pass) |

**What the phrasing tells us (judgement, not measurement)**

- People search for a **format**, not a product: "google sheets", "excel", "word", "google docs", "pdf",
  "printable". This is the single most important observation in this file. Our products are not those
  formats, so a Pin title that says only "bookkeeping template" attracts a buyer who wants a spreadsheet.
  Titles must name the outcome and the format honestly ("a tool that runs in your browser, no spreadsheet").
- "**free**" appears in almost every money cluster. Our products cost $39, so value content must earn the
  click, and product Pins must justify the price in the first line.
- "**reddit**" appears in nearly every cluster: people want opinions before buying. That is an opening for
  comparison content, not for more listicles.
- "**offline**" appears inside the pdf-redaction suggestions, and "to send via email" appears inside encrypt
  files. Those are the two exact intents ZOPAIR's privacy tools answer.
- The engineering clusters (cloud cost, kubernetes) return *jobs, services, consultants, books*. That is a
  B2B services vocabulary, which is why those products get low priority here.

---

## 2. Keyword map by cluster

Fields: primary keyword · supporting keywords · intent · board · content types · priority.
Priority: **P1** = build the month's content around it; **P2** = steady background; **P3** = credibility only.

### K1 — Small-business bookkeeping and profit  (O1)
- Primary: `small business bookkeeping spreadsheet`, `small business spreadsheet for income and expenses`
- Supporting: `bookkeeping template`, `profit tracker`, `business expense tracker`, `home business budget`,
  `separate business and personal finances`, `owner draws`, `bookkeeping for small business owners`
- Intent: looking for a way to see profit and keep business money apart
- Board: Small Business Solutions (B3)
- Content types: problem, comparison, guide, product offer
- Priority: **P1**
- Note: the format word "spreadsheet" dominates. Do not pretend to be a spreadsheet; be the thing that beats
  the spreadsheet, and say so in the description.

### K2 — Freelancer admin  (O9)
- Primary: `freelance invoice template`, `freelancer business toolkit`
- Supporting: `client onboarding checklist`, `freelance contract template`, `billable hours tracker`,
  `freelance rates`, `invoice tracker`, `freelance business admin`
- Intent: getting paid and staying organised
- Board: Freelancer Business Toolkit (B4)
- Content types: guide, list, explainer, use case
- Priority: **P1**
- Note: template supply is enormous. Differentiate with "what protects your money", not "another template".

### K3 — Privacy and redaction  (O2, O8)
- Primary: `redact pdf`, `remove personal information from pdf`, `pdf redaction tool offline`
- Supporting: `redact personal data`, `hide personal information in document`, `encrypt files`,
  `password protect a file`, `send file securely`, `data privacy tools`, `offline privacy tools`
- Intent: clean or lock a document before sending it
- Board: Data Privacy & Security Tools (B5)
- Content types: problem, explainer, comparison, product offer
- Priority: **P1** (thinnest competition found)

### K4 — Meeting notes to action items  (O4)
- Primary: `meeting notes template`, `action items template`
- Supporting: `meeting action tracker`, `meeting minutes template`, `how to take meeting notes`,
  `follow up after meeting`, `action item tracker`
- Intent: not losing what was agreed
- Board: Work Smarter & Save Time (B6)
- Content types: problem, explainer, guide
- Priority: **P2**

### K5 — Offboarding and access  (O7)
- Primary: `employee offboarding checklist`, `access revocation checklist`
- Supporting: `offboarding it checklist`, `revoke access`, `it checklist template`, `handover checklist`
- Intent: a departing employee, a contractor ending, a client handover
- Board: Work Smarter & Save Time (B6) and Data Privacy & Security Tools (B5)
- Content types: list, guide
- Priority: **P2**

### K6 — Invoice and PO checking  (O3)
- Primary: `invoice vs purchase order`, `invoice matching`
- Supporting: `3 way match`, `invoice audit checklist`, `accounts payable checklist`, `invoice approval`
- Intent: not paying a wrong invoice
- Board: Small Business Solutions (B3)
- Content types: explainer, comparison, use case
- Priority: **P2**

### K7 — Subscription and cloud spend  (O5, O6)
- Primary: `saas subscription audit`, `cloud cost optimization`
- Supporting: `software subscription tracker`, `reduce software costs`, `idle resources`, `cloud waste`,
  `aws cost saving checklist`
- Intent: stop paying for what is not used
- Board: Small Business Solutions (B3) and AI Tools & Automation (B1)
- Content types: list, explainer
- Priority: **P3** for cloud, **P2** for subscriptions

### K8 — Digital income, honestly  (O10)
- Primary: `digital products to sell`, `side hustle ideas from home`
- Supporting: `digital product ideas for beginners`, `passive income ideas that actually work`,
  `what to sell online`, `make money from home`
- Intent: wanting income, distrusting the content they find
- Board: Digital Income Opportunities (B7)
- Content types: guide, problem, list
- Priority: **P2** for reach (deliberately not P1: it attracts the least qualified traffic and the most
  compliance risk)

### K9 — Productivity and business systems  (O12)
- Primary: `productivity tools for busy professionals`, `business templates and systems`
- Supporting: `offline productivity tools`, `no subscription apps`, `time blocking`, `weekly planning`,
  `business systems for small business`, `one page business plan`
- Intent: working with less friction
- Board: Digital Products for Productivity (B2), Offline Productivity Tools (B9), Business Templates &
  Systems (B8)
- Content types: explainer, list, guide
- Priority: **P2**

### K10 — AI tools and automation  (O11)
- Primary: `ai tools for small business`, `ai automation for business`
- Supporting: `free ai tools for small business`, `ai tools for business owners`,
  `automation workflow small business`, `local ai tools`, `no subscription ai`
- Intent: figuring out what actually helps
- Board: AI Tools & Automation (B1)
- Content types: explainer, comparison, list
- Priority: **P2** (high competition, all affiliate-driven; our angle is "local and free", which is real)

### K11 — Engineering checks  (O13, O14)
- Primary: `kubernetes security checklist`
- Supporting: `kubernetes hardening checklist`, `k8s security best practices`, `yaml lint`,
  `schema drift`, `data pipeline monitoring`
- Intent: not failing a review or a deploy
- Board: AI Tools & Automation (B1)
- Content types: list, explainer
- Priority: **P3**

---

## 3. Keyword usage rules

1. **Board first, keyword second.** A Pin goes in the board whose description already contains its keyword
   family; Pinterest reads board context.
2. **Title carries the searched phrase once, in natural language.** No keyword stuffing, no pipes, no
   emoji-only titles.
3. **First 50 characters of the description carry the phrase**, because that is the part shown in previews.
4. **Two to four supporting phrases per description**, written as sentences.
5. **Never invent a term nobody searches.** If a phrase is not in section 1 or in a board description, it
   does not go in a title.
6. **Never use banned phrases** (see `COMPLIANCE.md`): "guaranteed", "passive income", "make $X", "get rich",
   "hack", "secret", "nobody tells you", "100%", "proven to sell".
7. **Revisit after 30 days** with the register: keep the phrasings that produced outbound clicks, drop the
   ones that produced none. The keyword file is expected to change every month.
8. **One phrasing per Pin family.** If two Pins target the same phrase identically, one of them is wasted;
   vary the angle instead.

## 4. What we deliberately do not target

- `notion template`, `canva template`, `printable` — huge volume, wrong format, our products are not those.
  Using them would attract a buyer we cannot satisfy, which produces refunds and a bad account reputation.
- `free bookkeeping spreadsheet` — the "free" intent cannot be satisfied by a $39 product; value content can
  mention it, product Pins cannot claim it.
- Anything with a competitor's brand name in the title (Adobe, Notion, Xero, QuickBooks, Zapier). Comparison
  content may name them in the body with an accurate statement; titles stay brand-neutral.
