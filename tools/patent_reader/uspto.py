"""Client for the USPTO's public patent search (ppubs.uspto.gov).

One request at a time, with pauses. The search was open without an account until
2027-01-08. If it then answers 401 or 403, a login has to be added in ``new_session``.
"""

import json
import re
import subprocess
import time

from patent_text import WORK

BASE = "https://ppubs.uspto.gov/api"


class Client:
    def __init__(self, name: str = "client"):
        self.folder = WORK / name  # cookies and response headers
        self.folder.mkdir(parents=True, exist_ok=True)
        self.new_session()

    def request(self, url: str, data=None) -> tuple[int, str, str]:
        headers, cookies = str(self.folder / "headers"), str(self.folder / "cookies")
        command = ["curl", "-s", "-m", "60", "-D", headers, "-b", cookies, "-c", cookies]
        command += ["-H", "Content-Type: application/json"]
        command += ["-H", "Referer: https://ppubs.uspto.gov/pubwebapp/"]
        if self.token:
            command += ["-H", f"X-Access-Token: {self.token}"]
        if data is not None:
            command += ["-X", "POST", "-d", json.dumps(data)]
        answer = subprocess.run(
            [*command, url], capture_output=True, text=True, errors="replace"
        ).stdout
        with open(headers, encoding="utf-8", errors="replace") as file:
            head = file.read()
        status = re.findall(r"HTTP/\S+ (\d+)", head)
        return int(status[-1]) if status else 0, answer, head

    def new_session(self) -> None:
        self.token = None
        _, answer, head = self.request(f"{BASE}/users/me/session", data=-1)
        self.case = json.loads(answer)["userCase"]["caseId"]
        self.token = re.search(r"(?im)^x-access-token: (\S+)", head)[1]

    def search(self, query: str, start: int = 0, count: int = 500) -> dict:
        """Granted patents, newest first. At most 500 are returned for one query."""
        data = {
            "start": start,
            "pageCount": count,
            "sort": "date_publ desc",
            "docFamilyFiltering": "familyIdFiltering",
            "searchType": 1,
            "familyIdEnglishOnly": True,
            "familyIdFirstPreferred": "US-PGPUB",
            "familyIdSecondPreferred": "USPAT",
            "familyIdThirdPreferred": "FPRS",
            "showDocPerFamilyPref": "showEnglish",
            "queryId": 0,
            "tagDocSearch": False,
            "query": {
                "caseId": self.case,
                "hl_snippets": "2",
                "op": "OR",
                "q": query,
                "queryName": query,
                "highlights": "0",
                "qt": "brs",
                "spellCheck": False,
                "viewName": "tile",
                "plurals": True,
                "britishEquivalents": True,
                "databaseFilters": [{"databaseName": "USPAT", "countryCodes": []}],
                "searchType": 1,
                "ignorePersist": True,
                "userEnteredQuery": query,
            },
        }
        for attempt in range(3):
            status, answer, _ = self.request(f"{BASE}/searches/searchWithBeFamily", data)
            if status == 200 and answer:
                return json.loads(answer)
            time.sleep(5 * (attempt + 1))
            if status in (401, 403):
                self.new_session()
        raise RuntimeError(f"search failed with status {status}: {answer[:200]}")

    def document(self, guid: str) -> dict | None:
        url = f"{BASE}/patents/highlight/{guid}?queryId=1&source=USPAT"
        for attempt in range(4):
            status, answer, _ = self.request(f"{url}&includeSections=true&uniqueId=")
            if status == 200 and answer:
                return json.loads(answer)
            if status in (401, 403):
                self.new_session()
            time.sleep(5 * (attempt + 1))
        return None
