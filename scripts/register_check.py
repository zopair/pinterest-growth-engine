#!/usr/bin/env python3
"""Validate and summarise the ZOPAIR Pinterest analytics register.

Standard library only. No network, no dependencies.

Usage:
    python3 scripts/register_check.py analytics/register.csv
    python3 scripts/register_check.py analytics/register.csv --summary
    python3 scripts/register_check.py --selftest

Exit codes: 0 = valid, 1 = validation errors, 2 = usage/IO problem.

Design rule: the summary keeps reach, interest, visits, conversion and revenue on
separate lines and never combines them into a single "performance" number.
A blank cell means "not measured"; 0 means "measured, and it was zero".
"""

from __future__ import annotations

import csv
import sys
import tempfile
import os

COLUMNS = [
    "pin_id", "board_id", "board_name", "content_type", "publish_date", "pin_url",
    "primary_keyword", "destination", "impressions", "saves", "outbound_clicks",
    "store_visits", "sales", "revenue_usd", "attribution", "status", "notes",
]

CONTENT_TYPES = {"problem", "explainer", "comparison", "list", "guide", "product_offer", "use_case"}
STATUSES = {"planned", "published", "paused", "retired"}
ATTRIBUTIONS = {"", "pin", "account", "unattributed"}
BOARDS = {f"B{i}" for i in range(1, 11)}
INT_FIELDS = ["impressions", "saves", "outbound_clicks", "store_visits", "sales"]


def _int(value: str, field: str, errors: list[str], pin: str) -> int | None:
    value = (value or "").strip()
    if value == "":
        return None
    try:
        number = int(value)
    except ValueError:
        errors.append(f"{pin}: {field} is not a whole number: {value!r}")
        return None
    if number < 0:
        errors.append(f"{pin}: {field} is negative: {number}")
        return None
    return number


def _money(value: str, errors: list[str], pin: str) -> float | None:
    value = (value or "").strip()
    if value == "":
        return None
    try:
        amount = float(value)
    except ValueError:
        errors.append(f"{pin}: revenue_usd is not a number: {value!r}")
        return None
    if amount < 0:
        errors.append(f"{pin}: revenue_usd is negative: {amount}")
        return None
    return amount


def validate(path: str) -> tuple[list[dict], list[str]]:
    errors: list[str] = []
    with open(path, newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        header = reader.fieldnames or []
        missing = [c for c in COLUMNS if c not in header]
        extra = [c for c in header if c not in COLUMNS]
        if missing:
            errors.append(f"missing columns: {', '.join(missing)}")
        if extra:
            errors.append(f"unexpected columns: {', '.join(extra)}")
        rows = list(reader)

    seen: set[str] = set()
    for row in rows:
        pin = (row.get("pin_id") or "").strip() or "<no pin_id>"
        if pin in seen:
            errors.append(f"{pin}: duplicate pin_id")
        seen.add(pin)
        if pin != "<no pin_id>" and not (pin.startswith("P") and pin[1:].isdigit()):
            errors.append(f"{pin}: pin_id should look like P01")

        board = (row.get("board_id") or "").strip()
        if board not in BOARDS:
            errors.append(f"{pin}: unknown board_id {board!r}")

        ctype = (row.get("content_type") or "").strip()
        if ctype not in CONTENT_TYPES:
            errors.append(f"{pin}: unknown content_type {ctype!r}")

        status = (row.get("status") or "").strip()
        if status not in STATUSES:
            errors.append(f"{pin}: unknown status {status!r}")

        attribution = (row.get("attribution") or "").strip()
        if attribution not in ATTRIBUTIONS:
            errors.append(f"{pin}: unknown attribution {attribution!r}")

        impressions = _int(row.get("impressions"), "impressions", errors, pin)
        clicks = _int(row.get("outbound_clicks"), "outbound_clicks", errors, pin)
        for field in ["saves", "store_visits", "sales"]:
            _int(row.get(field), field, errors, pin)
        revenue = _money(row.get("revenue_usd"), errors, pin)
        sales = _int(row.get("sales"), "sales", errors, pin)

        if impressions is not None and clicks is not None and clicks > impressions:
            errors.append(f"{pin}: outbound_clicks ({clicks}) exceed impressions ({impressions})")

        measured = any(
            (row.get(f) or "").strip() != ""
            for f in ["impressions", "saves", "outbound_clicks", "store_visits", "sales", "revenue_usd"]
        )
        if status == "planned" and measured:
            errors.append(f"{pin}: status is planned but metrics are filled in")
        if status == "published":
            if not (row.get("publish_date") or "").strip():
                errors.append(f"{pin}: published without publish_date")
            if not (row.get("pin_url") or "").strip().startswith("http"):
                errors.append(f"{pin}: published without a pin_url")
        if revenue is not None and (sales is None or sales == 0):
            errors.append(f"{pin}: revenue recorded with no sales")
        if sales is not None and sales > 0 and revenue is None and attribution != "unattributed":
            errors.append(f"{pin}: sales recorded without revenue (leave revenue blank only when unattributed)")

    return rows, errors


def summarise(rows: list[dict]) -> str:
    published = [r for r in rows if (r.get("status") or "").strip() == "published"]
    lines = [f"rows: {len(rows)}  published: {len(published)}  planned: "
             f"{sum(1 for r in rows if (r.get('status') or '').strip() == 'planned')}"]

    def total(field: str) -> tuple[int, int]:
        measured = [(r.get(field) or "").strip() for r in published]
        values = [int(v) for v in measured if v != ""]
        return sum(values), len(values)

    imp_sum, imp_n = total("impressions")
    save_sum, save_n = total("saves")
    click_sum, click_n = total("outbound_clicks")
    visit_sum, visit_n = total("store_visits")
    sales_sum, sales_n = total("sales")

    lines.append(f"REACH      impressions: {imp_sum if imp_n else 'not measured'} "
                 f"({imp_n}/{len(published)} pins measured)")
    lines.append(f"INTEREST   saves:       {save_sum if save_n else 'not measured'} "
                 f"({save_n}/{len(published)} pins measured)")
    lines.append(f"VISITS     outbound clicks: {click_sum if click_n else 'not measured'} "
                 f"({click_n}/{len(published)} pins measured)")
    if imp_sum > 0 and click_n:
        lines.append(f"           click rate: {click_sum / imp_sum:.4%} (clicks / impressions, measured pins only)")
    else:
        lines.append("           click rate: not computable (no impressions measured)")
    lines.append(f"CONVERSION store visits: {visit_sum if visit_n else 'not measured'} "
                 f"({visit_n}/{len(published)} pins measured)")
    lines.append(f"           sales: {sales_sum if sales_n else 'not measured'} "
                 f"({sales_n}/{len(published)} pins measured)")

    revenue = 0.0
    revenue_rows = 0
    for row in published:
        value = (row.get("revenue_usd") or "").strip()
        if value:
            revenue += float(value)
            revenue_rows += 1
    if revenue_rows:
        lines.append(f"REVENUE    net revenue (Gumroad): ${revenue:,.2f} across {revenue_rows} attributed pins")
    else:
        lines.append("REVENUE    net revenue (Gumroad): not measured")
    lines.append("note: these five lines are never combined. Reach is not interest, interest is not a visit, "
                 "and only revenue is money.")
    return "\n".join(lines)


def selftest() -> int:
    failures: list[str] = []

    def write(path: str, rows: list[dict]) -> None:
        with open(path, "w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=COLUMNS)
            writer.writeheader()
            for row in rows:
                writer.writerow({c: row.get(c, "") for c in COLUMNS})

    base = {
        "pin_id": "P01", "board_id": "B3", "board_name": "Board", "content_type": "problem",
        "publish_date": "2026-12-22", "pin_url": "https://www.pinterest.com/pin/1/",
        "primary_keyword": "kw", "destination": "https://example.com/",
        "impressions": "1000", "saves": "12", "outbound_clicks": "25",
        "store_visits": "", "sales": "", "revenue_usd": "", "attribution": "pin",
        "status": "published", "notes": "",
    }
    planned = {
        "pin_id": "P02", "board_id": "B3", "board_name": "Board", "content_type": "guide",
        "publish_date": "", "pin_url": "", "primary_keyword": "kw",
        "destination": "https://example.com/", "status": "planned",
    }

    bad_cases = {
        "clicks over impressions": {"outbound_clicks": "2000"},
        "revenue without sales": {"revenue_usd": "39", "sales": ""},
        "planned with metrics": {"status": "planned"},
        "unknown status": {"status": "live"},
        "unknown board": {"board_id": "B99"},
        "published without url": {"pin_url": ""},
        "negative impressions": {"impressions": "-5"},
        "duplicate pin_id": {"pin_id": "P02"},
        "sales without revenue": {"sales": "1", "attribution": "pin"},
    }

    with tempfile.TemporaryDirectory() as tmp:
        good_path = os.path.join(tmp, "good.csv")
        write(good_path, [base, planned])
        rows, errors = validate(good_path)
        if errors:
            failures.append(f"good file produced errors: {errors}")
        if len(rows) != 2:
            failures.append("good file did not parse two rows")
        summary = summarise(rows)
        if "2.5000%" not in summary:
            failures.append(f"click rate wrong in summary: {summary}")
        if "not measured" not in summary:
            failures.append("summary did not mark unmeasured fields")

        for name, override in bad_cases.items():
            row = dict(base)
            row.update(override)
            rows_in = [row, planned] if name == "duplicate pin_id" else [row]
            bad_path = os.path.join(tmp, "bad.csv")
            write(bad_path, rows_in)
            _, bad_errors = validate(bad_path)
            if not bad_errors:
                failures.append(f"case '{name}' was not rejected")

        missing_path = os.path.join(tmp, "missing.csv")
        with open(missing_path, "w", encoding="utf-8") as handle:
            handle.write("pin_id,board_id\nP01,B1\n")
        _, header_errors = validate(missing_path)
        if not any("missing columns" in e for e in header_errors):
            failures.append("missing columns were not detected")

    if failures:
        print("SELFTEST FAILED")
        for failure in failures:
            print(" -", failure)
        return 1
    print(f"SELFTEST PASSED: {len(bad_cases)} invalid cases rejected, valid file accepted, "
          f"summary arithmetic verified, header check verified")
    return 0


def main(argv: list[str]) -> int:
    if "--selftest" in argv:
        return selftest()
    args = [a for a in argv if not a.startswith("--")]
    if not args:
        print(__doc__)
        return 2
    path = args[0]
    if not os.path.exists(path):
        print(f"no such file: {path}")
        return 2
    rows, errors = validate(path)
    if errors:
        print(f"INVALID: {len(errors)} problem(s)")
        for error in errors:
            print(" -", error)
        return 1
    print(f"VALID: {len(rows)} rows, field contract satisfied")
    if "--summary" in argv:
        print()
        print(summarise(rows))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
