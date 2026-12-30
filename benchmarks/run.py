"""Runs the lens models of one package version and compares them with the expected results.

    python benchmarks/run.py optiland 0.7.1
    python benchmarks/run.py optiland 0.7.1 US9128273B2

Run it with the Python that has that version of the package installed. It writes one CSV next to
each model and SUMMARY.md. The rules are in INSTRUCTIONS.md.
"""

import argparse
import contextlib
import csv
import importlib
import io
import json
import math
import os
import runpy
import signal
import sys
import warnings
from functools import partial
from importlib import metadata
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "tools"))

from atlas import expected, lens_files, lens_id  # noqa: E402

FIELDS = [
    "id", "quantity", "conditions", "unit", "expected", "tolerance", "evidence", "result",
    "difference", "status",
]  # fmt: skip
MISS_FIELDS = ["lens", "id", "expected", "unit", "tolerance", "result", "cause", "reason"]
STATUSES = ["pass", "fail", "unsupported", "error", "not calculated"]
TIME_LIMIT = 600
MAIN_MODULE = {"optiland": "optiland.optic", "rayoptics": "rayoptics.environment"}  # to load once
EVIDENCE = [
    ("printed", "printed"),
    ("read from plots", "plot"),
    ("from Zemax reports", "zemax"),
    ("all", None),
]


class OutOfTime(Exception):
    pass


def prepare(package):
    """Once for each worker process. The package is loaded here, so that every model starts fast."""
    os.environ.update(OMP_NUM_THREADS="1", QT_QPA_PLATFORM="offscreen")
    warnings.simplefilter("ignore")
    importlib.import_module(MAIN_MODULE.get(package, package))


def run_model(model):
    """Returns (values, message). Without values, the message says why."""

    def stop(*_):
        raise OutOfTime

    output = io.StringIO()
    if hasattr(signal, "SIGALRM"):  # not on Windows
        signal.signal(signal.SIGALRM, stop)
        signal.alarm(TIME_LIMIT)
    try:
        with contextlib.redirect_stdout(output):
            runpy.run_path(str(model), run_name="__main__")
    except OutOfTime:
        return None, f"no result after {TIME_LIMIT} s"
    except (Exception, SystemExit) as problem:
        return None, f"{type(problem).__name__}: {problem}"
    finally:
        if hasattr(signal, "SIGALRM"):
            signal.alarm(0)
    lines = output.getvalue().strip().splitlines()
    if not lines:
        return None, "no output"
    if lines[-1].startswith("UNSUPPORTED:"):
        return None, lines[-1]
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
        elif values[row["id"]] is None:
            line["status"] = "not calculated"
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
        "| values | pass | fail | unsupported | error | not calculated |",
        "|---|---|---|---|---|---|",
    ]
    for label, evidence in EVIDENCE:
        text.append(f"| {label} | " + " | ".join(str(count(every, s, evidence)) for s in STATUSES) + " |")
    causes = {}
    if (folder / "causes.csv").exists():
        with open(folder / "causes.csv", encoding="utf-8") as lines:
            causes = {(r["lens"], r["id"]): (r["cause"], r["reason"]) for r in csv.DictReader(lines)}
    misses = []
    for name, rows in results.items():
        for r in rows:
            if r["status"] in ("fail", "error"):
                cause, reason = causes.get((name, r["id"]), ("not looked at", ""))
                misses.append(
                    {"lens": name, **{k: r[k] for k in MISS_FIELDS[1:-2]}, "cause": cause, "reason": reason}
                )
    with open(folder / "misses.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, MISS_FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(misses)
    text += [
        "",
        f"{len(results)} lenses have a model. Every miss is in [misses.csv](misses.csv), and the values of a "
        "lens are in the CSV file next to its model.",
        "",
        "| cause of the miss | values | lenses |",
        "|---|---|---|",
    ]
    for cause in ("source", "package", "unknown", "not looked at"):
        rows = [m for m in misses if m["cause"] == cause]
        text.append(f"| {cause} | {len(rows)} | {len({m['lens'] for m in rows})} |")
    if (folder / "bugs.md").exists():
        text += ["", "## Bugs of the package that these lenses show", ""]
        text.append((folder / "bugs.md").read_text(encoding="utf-8").strip())
    if (folder / "issues.csv").exists():
        text += ["", "## Reported to the authors", "", "| problem | issue |", "|---|---|"]
        with open(folder / "issues.csv", encoding="utf-8") as lines:
            for r in csv.DictReader(lines):
                project, _, number = r["url"].removeprefix("https://github.com/").split("/")[1:]
                text.append(f"| {r['problem']} | [{project} #{number}]({r['url']}) |")
    text += ["", "## Misses caused by the package", ""]
    text += ["| lens | id | expected | tolerance | result | reason |", "|---|---|---|---|---|---|"]
    for m in misses:
        if m["cause"] == "package":
            value = f"{m['expected']} {m['unit']}".strip()
            text.append(
                f"| [{m['lens']}]({m['lens']}.py) | `{m['id']}` | {value} | {m['tolerance']} | {m['result']} | "
                f"{m['reason']} |"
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
    # A worker is replaced after 200 models, so that nothing piles up in memory.
    with Pool(args.jobs, prepare, [args.package], maxtasksperchild=200) as pool:
        for name, rows, message in pool.imap(partial(run_lens, folder), paths):
            counts = ", ".join(f"{count(rows, s)} {s}" for s in STATUSES if count(rows, s))
            print(f"{name}: {counts} {message}".rstrip())
    summary(folder, args.package, args.version)


if __name__ == "__main__":
    main()
