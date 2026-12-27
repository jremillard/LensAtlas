"""Find lens patents at the USPTO and download their text to ``downloads/patent_text``.

Patents in ``catalog/examined.csv`` have been looked at before and are skipped,
and so are texts that are already there. So this only fetches what is new:

    python tools/patent_reader/download.py                      # granted since the last run
    python tools/patent_reader/download.py --since 19760101     # everything new, any year
    python tools/patent_reader/download.py --query 'zernike AND G02B17/$.cpc.' \
        --since 20000101
    python tools/patent_reader/download.py --again zernike      # listed before, and with
                                                                # that special surface
    python tools/patent_reader/download.py --again all          # every listed text again

``--dry-run`` only counts. The default query is the one behind the present list. Only one
request runs at a time, about 45 documents a minute.
"""

# ruff: noqa: E501

import argparse
import datetime
import gzip
import json
import re
import time

from patent_text import TEXTS
from uspto import Client

import examined  # noqa: I001, patent_text sets the path

QUERY = '(G02B13/$.cpc. OR G02B9/$.cpc. OR G02B15/$.cpc.) AND "focal length" AND abbe'
FIELDS = (
    "guid inventionTitle datePublished assigneeName inventorsShort "
    "cpcInventiveFlattened pageCount imageLocation abstractHtml descriptionHtml "
    "claimsHtml briefHtml"
).split()


def searched() -> list[dict]:
    """The US patents in the list of examined sources, with the USPTO's names of them."""
    rows = []
    for row in examined.load():
        patent = re.fullmatch(r"US((?:RE)?\d+)([A-Z]\d?)", row["source"])
        if patent:
            guid = f"US-{patent[1]}-{patent[2]}"
            rows.append({**row, "guid": guid, "date": row["published"]})
    return rows


def quarters(since: str) -> list[tuple[str, str]]:
    """Date ranges short enough to stay below the limit of 500 results."""
    today = datetime.date.today().strftime("%Y%m%d")
    ranges = []
    for year in range(int(since[:4]), int(today[:4]) + 1):
        for a, b in (
            ("0101", "0331"),
            ("0401", "0630"),
            ("0701", "0930"),
            ("1001", "1231"),
        ):
            first, last = max(f"{year}{a}", since), f"{year}{b}"
            if first <= last and first <= today:
                ranges.append((first, last))
    return ranges


def find(client: Client, query: str, since: str) -> list[str]:
    found = []
    for first, last in quarters(since):
        answer = client.search(f'({query}) AND @pd>="{first}" AND @pd<="{last}"')
        hits = answer.get("patents") or answer.get("docs") or []
        found += [hit["guid"] for hit in hits]
        total = answer.get("numFound") or 0
        note = "  MORE THAN RETURNED, use a narrower query" if total > len(hits) else ""
        print(f"{first} to {last}: {len(hits)} of {total}{note}", flush=True)
        time.sleep(1)
    return found


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--query", default=QUERY)
    parser.add_argument("--since", help="first date of grant, YYYYMMDD")
    parser.add_argument(
        "--again", help="'all', or a word from the special_features column"
    )
    parser.add_argument("--dry-run", action="store_true")
    options = parser.parse_args()
    rows = searched()
    if options.again:
        wanted = [
            row["guid"]
            for row in rows
            if options.again == "all" or options.again in row["special_features"].split()
        ]
        client = None
    else:
        since = options.since or max(
            r["date"] for r in rows if r["read_by"] == "program"
        ).replace("-", "")
        known = {row["guid"] for row in rows}
        client = Client()
        wanted = [g for g in find(client, options.query, since) if g not in known]
    TEXTS.mkdir(parents=True, exist_ok=True)
    wanted = [g for g in dict.fromkeys(wanted) if not (TEXTS / f"{g}.gz").exists()]
    print(len(wanted), "to download")
    if options.dry_run or not wanted:
        return
    client = client or Client()
    for i, guid in enumerate(wanted):
        start = time.time()
        document = client.document(guid)
        if document is None:
            print("failed:", guid, flush=True)
            continue
        part = TEXTS / f"{guid}.part"
        with gzip.open(part, "wt", encoding="utf-8") as file:
            json.dump({field: document.get(field) for field in FIELDS}, file)
        part.rename(TEXTS / f"{guid}.gz")
        if i % 50 == 49:
            print(i + 1, "done", flush=True)
        time.sleep(max(0.3, 1.0 - (time.time() - start)))


if __name__ == "__main__":
    main()
