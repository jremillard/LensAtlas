"""Runs the lens models of one package version and compares them with the expected results.

    python benchmarks/run.py optiland 0.7.1
    python benchmarks/run.py optiland 0.7.1 US9128273B2

Run it with the Python that has that version of the package installed. It writes one CSV next to
each model and SUMMARY.md. The rules are in INSTRUCTIONS.md.
"""

import argparse
import csv
import json
import math
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from importlib import metadata
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "tools"))

from atlas import expected, lens_files, lens_id  # noqa: E402

FIELDS = [
    "id", "quantity", "conditions", "unit", "expected", "tolerance", "evidence", "result",
    "difference", "status",
]  # fmt: skip
STATUSES = ["pass", "fail", "unsupported", "error"]
TIME_LIMIT = 600
EVIDENCE = [
    ("printed", "printed"),
    ("read from plots", "plot"),
    ("from Zemax reports", "zemax"),
    ("all", None),
]


def run_model(model):
    """Returns (values, message). Without values, the message says why."""
    environment = {**os.environ, "OMP_NUM_THREADS": "1", "QT_QPA_PLATFORM": "offscreen"}
    try:
        done = subprocess.run(
            [sys.executable, "-W", "ignore", model.name],
            cwd=model.parent, env=environment, capture_output=True, text=True, timeout=TIME_LIMIT,
        )  # fmt: skip
    except subprocess.TimeoutExpired:
        return None, f"no result after {TIME_LIMIT} s"
    lines = done.stdout.strip().splitlines()
    if lines and lines[-1].startswith("UNSUPPORTED:"):
        return None, lines[-1]
    if done.returncode or not lines:
        return None, (done.stderr.strip().splitlines() or ["no output"])[-1]
    try:
        return json.loads(lines[-1]), ""
    except json.JSONDecodeError:
        return None, "the last line is not JSON"


def compare(rows, values, message):
    for row in rows:
        line = {key: row[key] for key in ("id", "quantity", "conditions", "unit", "evidence")}
        line |= {"expected": row["value"], "tolerance": row["tolerance"]}
        if values is None:
            line["status"] = "unsupported" if message.startswith("UNSUPPORTED:") else "error"
        elif row["id"] not in values:
            line["status"] = "error"
        else:
            result = float(values[row["id"]])
            difference = result - float(row["value"])
            line["result"], line["difference"] = f"{result:.6g}", f"{difference:.3g}"
            # A value that is not a number means that the ray was lost: a fail.
            within = math.isfinite(difference) and abs(difference) <= float(row["tolerance"])
            line["status"] = "pass" if within else "fail"
        yield line


def run_lens(folder, path):
    name = lens_id(path)
    model = folder / f"{name}.py"
    values, message = run_model(model)
    rows = list(compare(expected(path.read_text(encoding="utf-8")), values, message))
    with open(model.with_suffix(".csv"), "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, FIELDS, restval="", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    return name, rows, message


def count(rows, status, evidence=None):
    return sum(r["status"] == status and evidence in (None, r["evidence"]) for r in rows)


def summary(folder, package, version):
    """Built from the CSV files, so that a run of one lens keeps the others."""
    results = {}
    for path in lens_files():
        file = folder / f"{lens_id(path)}.csv"
        if file.exists():
            with open(file, encoding="utf-8") as lines:
                results[lens_id(path)] = list(csv.DictReader(lines))
    every = [row for rows in results.values() for row in rows]
    text = [
        f"# {package} {version}: results",
        "",
        "Written by `benchmarks/run.py`. The causes and reasons of the misses come from "
        "[causes.csv](causes.csv).",
        "",
        "| values | pass | fail | unsupported | error |",
        "|---|---|---|---|---|",
    ]
    for label, evidence in EVIDENCE:
        text.append(f"| {label} | " + " | ".join(str(count(every, s, evidence)) for s in STATUSES) + " |")
    text += ["", "| lens | pass | fail | unsupported | error | misses |", "|---|---|---|---|---|---|"]
    for name, rows in results.items():
        misses = ", ".join(f"`{r['id']}`" for r in rows if r["status"] == "fail")
        counts = " | ".join(str(count(rows, s)) for s in STATUSES)
        text.append(f"| [{name}]({name}.csv) | {counts} | {misses} |")
    causes = {}
    if (folder / "causes.csv").exists():
        with open(folder / "causes.csv", encoding="utf-8") as lines:
            causes = {(r["lens"], r["id"]): (r["cause"], r["reason"]) for r in csv.DictReader(lines)}
    text += ["", "## Misses", "", "| lens | id | expected | tolerance | result | cause | reason |"]
    text.append("|---|---|---|---|---|---|---|")
    for name, rows in results.items():
        for r in rows:
            if r["status"] == "fail":
                value = f"{r['expected']} {r['unit']}".strip()
                cause, reason = causes.get((name, r["id"]), ("not looked at", ""))
                text.append(
                    f"| {name} | `{r['id']}` | {value} | {r['tolerance']} | {r['result']} | {cause} | {reason} |"
                )
    (folder / "SUMMARY.md").write_text("\n".join(text) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    parser.add_argument("package")
    parser.add_argument("version")
    parser.add_argument("lens", nargs="?", default="", help="only lenses with this in their path")
    parser.add_argument("--jobs", type=int, default=min(4, os.cpu_count() or 1))
    args = parser.parse_args()

    installed = metadata.version(args.package)
    if installed != args.version:
        sys.exit(f"{args.package} {installed} is installed, not {args.version}")
    folder = HERE / args.package / args.version
    paths = [p for p in lens_files() if args.lens in lens_id(p) and (folder / f"{lens_id(p)}.py").exists()]
    if not paths:
        sys.exit("no model found")
    with ThreadPoolExecutor(args.jobs) as pool:
        for name, rows, message in pool.map(lambda p: run_lens(folder, p), paths):
            counts = ", ".join(f"{count(rows, s)} {s}" for s in STATUSES if count(rows, s))
            print(f"{name}: {counts} {message}".rstrip())
    summary(folder, args.package, args.version)


if __name__ == "__main__":
    main()
