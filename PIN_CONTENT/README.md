# PIN_CONTENT — design system and production status

Owner: ALY HUSSEIN ZOPAIR. Written 2026-12-20.

## Status

| Element | State |
|---|---|
| Copy for 30 Pins (title, description, keywords, CTA, destination, design brief, alt text) | IMPLEMENTED |
| Pin images | **BLOCKED** — no image tool has been authorised for this project |
| Anything published to Pinterest | NOT DONE |

The owner's instruction for this project is that Pin images come only from Google tools, and that if those
are unavailable the deliverable is the copy plus a design brief with the visual marked BLOCKED rather than
using anything copyrighted. No Google image tool was available to this build, so every Pin below carries a
complete design brief and no image was produced. Nothing copyrighted, stock, or scraped was used anywhere.

**To unblock:** either authorise an image tool for this project (the platform has an image generator
available), or hand the design briefs to a designer. Each brief specifies canvas size, template, exact
overlay text, palette, imagery instruction and alt text, so either route produces the same result.

## Canvas and file rules

- **Size:** 1000 x 1500 px (2:3), PNG, sRGB. This is the ratio that takes the most vertical space in the feed
  without being cropped.
- **Safe area:** keep all text at least 60 px from every edge.
- **Text size:** headline at least 64 px; nothing below 28 px. Pins are read on a phone at thumbnail size.
- **One idea per Pin.** If the headline needs a comma to make sense, it is two Pins.
- **No faces, no stock photography, no other brand's logo, no screenshots of other people's products.**
- **No text on the bottom 15%** where Pinterest overlays its own UI.

## Palette (matches the ZOPAIR storefront)

| Token | Hex | Use |
|---|---|---|
| ink | `#16232B` | background or headline text |
| cream | `#F5F1E8` | background or headline text |
| teal | `#0E5B62` | accent bar, small labels |
| gold | `#B58A2F` | one accent element per Pin, never more |
| line | `#DDE6EA` | dividers, frames |

## Typography

- Headline: a serif (Iowan Old Style / Palatino / Georgia fallback). Weight regular, tight leading.
- Body and labels: system sans (SF / Segoe UI / Roboto).
- All caps only for a short label of three words or fewer, letter-spaced.

## Templates

**T1 — Statement.** Cream background, ink headline centred, a 6 px gold rule above the headline, small ZOPAIR
wordmark bottom-left. For problem Pins and single strong claims.

**T2 — List.** Ink background, cream headline top, 3-5 numbered rows in cream, gold numbers. For guides.

**T3 — Comparison.** Split vertically: left panel cream labelled "TEMPLATE", right panel ink labelled "TOOL",
one short line each. For comparisons.

**T4 — Screenshot.** Cream background, headline top, the product's own interface inside a simple browser frame
with a 1 px `line` border, no device mockup, no perspective. For product Pins.

**T5 — Question.** Cream background, the question as the headline, one answer line in teal beneath, gold rule
between. For explainers.

## Writing rules that apply to every Pin

1. The title is the searched phrase in natural language plus a specific outcome. No clickbait, no invented
   numbers, no "guaranteed".
2. The description opens with the keyword phrase in the first 50 characters, then explains who it is for, then
   one clear call to action.
3. No income promises. No "passive income". No "make $X". No claim about the product that its own listing does
   not support.
4. Destination links are the product's real Gumroad page or the storefront. Never a link shortener, never a
   tracking redirect.
5. Alt text describes what the image shows, for accessibility, not for keywords.

## File index

| File | Pins |
|---|---|
| `pins-01-10.md` | P01-P10 — bookkeeping, income, business systems, AI |
| `pins-11-20.md` | P11-P20 — AI, productivity, freelancer admin |
| `pins-21-30.md` | P21-P30 — privacy, work smarter, offline, product offers |
