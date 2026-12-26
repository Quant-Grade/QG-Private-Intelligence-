"""Quant-Grade / Private Intelligence | Offline teaching edition, Python 3.11+."""
import argparse
import json
from pathlib import Path
import sqlite3
from contextlib import closing


def evaluate(requests):
    rows, count, holds = [], 0, 0
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute("""CREATE TABLE queue (
            sender TEXT, invoice TEXT, total INTEGER, status TEXT,
            PRIMARY KEY(sender, invoice))""")
        for number, (sender, invoice, lines, total, confirmed) in enumerate(requests, 1):
            if sender not in ("Orchard", "Oak") or not invoice:
                note = "Review identity"
            elif not lines or any(type(x) is not int or x < 0 for x in lines) or sum(lines) != total:
                note = "Check arithmetic"
            else:
                state = "draft" if confirmed else "unknown"
                with db:
                    inserted = db.execute(
                        "INSERT INTO queue VALUES (?,?,?,?) ON CONFLICT DO NOTHING",
                        (sender, invoice, total, state)).rowcount
                if inserted:
                    note = "Draft reserved" if confirmed else "Reconcile"
                    count += int(confirmed)
                else:
                    amount, prior = db.execute(
                        "SELECT total,status FROM queue WHERE sender=? AND invoice=?",
                        (sender, invoice)).fetchone()
                    if amount != total:
                        note = "Changed amount"
                    else:
                        note = "Duplicate" if prior == "draft" else "Reconcile"
            ok = note in ("Draft reserved", "Duplicate")
            holds += int(not ok)
            rows.append((f"Arrival {number}", note, ok))
    rows.append(("Draft count", str(count), not holds))
    return ("Review needed" if holds else f"Drafts reserved / {count}"), rows


def cases():
    return json.loads(Path(__file__).with_name("cases.json").read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, help="a JSON object with the named inputs for one case")
    args = parser.parse_args()
    runs = cases() if not args.input else [
        {"title": "Custom", "input": json.loads(args.input.read_text(encoding="utf-8"))}
    ]
    for case in runs:
        answer, rows = evaluate(**case["input"])
        print(f"\n{case['title']} | {answer}")
        for key, value, ok in rows:
            print(f"  {key:24} {value}  [{'OK' if ok else 'CHECK'}]")


if __name__ == "__main__":
    main()
