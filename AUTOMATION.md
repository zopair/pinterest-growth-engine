# AUTOMATION — the monthly loop, and why there is no bot

Owner: ALY HUSSEIN ZOPAIR. Created 2026-12-20.

The brief allows GitHub Actions only where genuinely needed, without wasting minutes, and forbids automation
that breaks Pinterest's terms. The honest answer for this phase: **no automation is needed, and none was
built.** This file explains what runs by hand, what a future agent may take over, and exactly where the line
is.

---

## 1. Why there is no automated poster

- Pinterest's Terms of Service govern automated access, and the public API requires an approved developer app.
  Building an unofficial poster means scraping or driving the site with a script, which is the single fastest
  way to get an account restricted.
- GitHub Actions on this account are not a usable runtime: the account's Actions billing is stopped, so
  workflows do not start. A workflow that silently never runs is worse than no workflow.
- The volume is 1 to 5 Pins a day. Pinterest's own scheduler handles that in a few minutes a month, with zero
  infrastructure and zero risk.

So the loop below is deliberately manual, and it is short enough that manual is not a burden.

## 2. The monthly loop

Run it on the first working day of each month. Estimated 45 minutes.

| Step | What happens | Who | Output |
|---|---|---|---|
| 1. Pull new topics | Read the Pinterest home feed and search suggestions in the four core clusters; note new phrasings and new competitor formats | Owner or agent | additions to `MARKET_RESEARCH.md` with source and date |
| 2. Review performance | Run `scripts/register_check.py analytics/register.csv --summary`; apply the decision table in `ANALYTICS.md` | Agent can do this from the register alone | revised titles, moved Pins, retired Pins |
| 3. Pick the best opportunities | Choose at most two clusters for next month, by outbound clicks, not by saves | Owner decides, agent recommends | decision written in the log below |
| 4. Produce new content | Write 5 to 10 new Pins in the chosen clusters, same format as `PIN_CONTENT/` | Agent drafts, owner approves | new Pin files |
| 5. Refine keywords and designs | Update `KEYWORDS.md` with what worked; change the template of any Pin family with no clicks | Agent | updated `KEYWORDS.md` |
| 6. Find new products | Check whether the winning cluster has a product gap; propose, never build | Agent proposes, owner approves | entry in `MARKET_RESEARCH.md` |
| 7. Document results and recommendations | Append to the log below and to `CHANGELOG.md` | Agent | monthly entry |

## 3. Division of labour

**An agent may do without asking:** read the register, compute the summary, draft new Pin copy and design
briefs, update keyword files, propose product ideas, write the monthly log.

**The owner does:** create the account, publish Pins, decide which clusters get the next month, approve any
new product, and anything that spends money or changes a price.

**Nobody does:** scrape Pinterest, post automatically, buy ads, send marketing messages, or create accounts
on other platforms for this project.

## 4. Monthly log

Append one row per month. Do not backfill rows that did not happen.

| Month | Pins published | Best cluster (by outbound clicks) | Decision taken | Owner action outstanding |
|---|---|---|---|---|
| 2026-12 (build month) | 0 | — | System built, nothing published | Create the business account; produce the 30 images |

## 5. If the loop is handed to an agent later

The agent needs, in one message: this repo, the branch name, the register path, the decision table in
`ANALYTICS.md`, and the rule that publishing stays with the owner. Everything else it needs is in the files.

## 6. Rate and pacing rules

- Never more than 5 Pins in one day.
- Never the same image to two boards within 30 days.
- Never more than 10 outbound clicks' worth of edits in one session on an existing Pin (rewriting a live Pin's
  destination repeatedly looks like link churn).
- If Pinterest shows any challenge, stop for the day. A challenge is a signal, not an obstacle to work around.

## 7. Cost

Zero. No paid tool, no hosting, no API, no subscription. The only recurring cost of this system is the owner's
time.
