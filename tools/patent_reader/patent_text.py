"""The downloaded text of a patent, without its markup."""

import gzip
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TEXTS = ROOT / "downloads" / "patent_text"
WORK = ROOT / "downloads" / "work"
READING = ROOT / "downloads" / "reading"  # what read.py found, for import_patents.py


sys.path.insert(0, str(ROOT / "tools"))  # for atlas.py and examined.py


def load(guid: str) -> dict:
    with gzip.open(TEXTS / f"{guid}.gz", "rt", encoding="utf-8") as file:
        return json.load(file)


def text(guid: str) -> tuple[dict, str]:
    """The record of the USPTO and the description as plain text. ``guid`` is the
    USPTO's name of the document, such as US-10007087-B2."""
    record = load(guid)
    body = (record["briefHtml"] or "") + " ## " + (record["descriptionHtml"] or "")
    body = re.sub(r"<br ?/?>", "\n", body)
    body = re.sub(r"<sub>(.*?)</sub>", r"\1", body)
    body = re.sub(r"<sup>(.*?)</sup>", r"^\1", body)
    body = re.sub("<[^>]+>", "", body)
    return record, html.unescape(body).replace("−", "-").replace("\u2009", " ")
