"""Offline comparison of two runs on the same tasks. No network or project writes."""
import argparse
import csv
import json
import re
import sys
from collections import defaultdict
from decimal import Decimal, localcontext
from pathlib import Path

SIDES = ("baseline", "candidate")
FIELDS = ("task_id", "slice") + tuple(
    f"{side}_{field}" for side in SIDES for field in ("success", "critical", "cost")
)
ZERO = Decimal(0)


def parse_row(row):
    if None in row or any(not value or not value.strip() for value in row.values()):
        raise ValueError("missing or extra field")
    data = {"task_id": row["task_id"].strip(), "slice": row["slice"].strip()}
    for side in SIDES:
        for field in ("success", "critical"):
            key = f"{side}_{field}"
            if row[key] not in ("0", "1"):
                raise ValueError(f"{key} needs 0 or 1, unresolved outcomes cannot be scored")
            data[key] = int(row[key])
        if data[f"{side}_success"] and data[f"{side}_critical"]:
            raise ValueError("critical failures cannot count as successes")
        key = f"{side}_cost"
        if not re.fullmatch(r"[0-9]{1,15}(?:\.[0-9]{1,12})?", row[key]):
            raise ValueError(f"{key} needs a nonnegative decimal (15 integer, 12 fractional digits max)")
        data[key] = Decimal(row[key])
    return data


def summarize(rows):
    n = len(rows)
    result = {"tasks": n}
    for side in SIDES:
        successes = sum(r[f"{side}_success"] for r in rows)
        costs = sorted(r[f"{side}_cost"] for r in rows)
        total = sum(costs, ZERO)
        result[side] = {
            "successes": successes, "success_rate": successes / n,
            "critical_failures": sum(r[f"{side}_critical"] for r in rows),
            "total_cost": str(total),
            "cost_per_success": str(total / successes) if successes else None,
            "task_cost_p50": str(costs[(n - 1) // 2]),
            "task_cost_p95": str(costs[(95 * n - 1) // 100]),
        }
    wins = sum(r["candidate_success"] > r["baseline_success"] for r in rows)
    losses = sum(r["candidate_success"] < r["baseline_success"] for r in rows)
    result.update(recovered=wins, regressed=losses, success_delta_pp=(wins-losses)*100/n,
                  new_critical=sum(r["candidate_critical"] > r["baseline_critical"] for r in rows))
    return result


def compare(path, currency):
    groups = defaultdict(list)
    rows = []
    seen = set()
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        if not reader.fieldnames or sorted(reader.fieldnames) != sorted(FIELDS):
            raise ValueError("expected columns: " + ",".join(FIELDS))
        for raw in reader:
            try:
                row = parse_row(raw)
                if row["task_id"] in seen:
                    raise ValueError("duplicate task_id")
            except ValueError as exc:
                raise ValueError(f"line {reader.line_num}: {exc}") from exc
            seen.add(row["task_id"])
            rows.append(row)
            groups[row["slice"]].append(row)
    if not rows:
        raise ValueError("no paired tasks")
    with localcontext() as ctx:
        ctx.prec = 48
        return {"scope": "descriptive_paired_replay", "currency": currency,
                "overall": summarize(rows),
                "slices": {key: summarize(group) for key, group in sorted(groups.items())}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path)
    parser.add_argument("--currency", required=True, help="One currency for all costs, e.g. CNY")
    args = parser.parse_args()
    if not re.fullmatch("[A-Z]{3}", args.currency):
        parser.error("currency must use three uppercase letters")
    try:
        result = compare(args.csv_file, args.currency)
    except (ValueError, OSError, csv.Error) as exc:
        print(f"Cannot compare: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
