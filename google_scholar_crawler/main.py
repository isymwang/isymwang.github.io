"""Save the verified all-time citation total for one public Scholar profile."""
import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qs, urlencode, urlsplit
from urllib.request import Request, urlopen

from lxml import html
from lxml.etree import ParserError


def stop_sync(reason):
    # Report only controlled diagnostics. Never publish the returned HTML or a secret.
    message = f"{reason} Keeping the last verified total until the next scheduled check."
    if os.getenv("GITHUB_ACTIONS") == "true":
        print(f"::error title=Google Scholar::{message}")
        if os.getenv("GITHUB_STEP_SUMMARY"):
            with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as summary:
                summary.write(f"### Google Scholar\n\n{message}\n")
    raise SystemExit(message)


def parse_profile(source, scholar_id):
    page = html.fromstring(source)
    # A sign-in page, challenge or a different author's profile must never replace the total.
    canonical = page.xpath('//link[@rel="canonical"]/@href')
    if canonical:
        users = parse_qs(urlsplit(canonical[0]).query).get("user")
    else:
        # Some profiles omit the canonical link. Use one article link only for identification.
        href = page.xpath('string((//a[contains(@href, "citation_for_view=")])[1]/@href)')
        users = parse_qs(urlsplit(href).query).get("user")
    if users != [scholar_id]:
        raise ValueError("Scholar profile missing or incorrect. Keeping the previous count.")

    tables = page.xpath('//table[@id="gsc_rsb_st"]')
    if len(tables) != 1:
        raise ValueError("Missing Scholar citation table.")
    table = tables[0]
    # Read Citations / All, never the recent-years total, h-index or sum of visible papers.
    if table.xpath("normalize-space(thead/tr/th[2])") != "All":
        raise ValueError("Cannot identify the all-time column.")
    counts = table.xpath('tbody/tr[normalize-space(td[1])="Citations"]/td[2]')
    value = counts[0].text_content().strip() if len(counts) == 1 else ""
    if not re.fullmatch(r"[0-9]+|[0-9]{1,3}(?:,[0-9]{3})+", value):
        raise ValueError("Missing or invalid all-time citation count.")
    return {
        "scholar_id": scholar_id,
        "updated": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "citedby": int(value.replace(",", "")),
    }


def main():
    snapshot = Path(__file__).resolve().parents[1] / "_data" / "scholar.json"
    previous = json.loads(snapshot.read_text(encoding="utf-8"))
    scholar_id = os.getenv("GOOGLE_SCHOLAR_ID", "").strip() or previous["scholar_id"]
    if scholar_id != previous["scholar_id"]:
        stop_sync("GOOGLE_SCHOLAR_ID does not match the homepage profile.")
    query = urlencode({"user": scholar_id, "hl": "en"})
    request = Request("https://scholar.google.com/citations?" + query,
                      headers={"User-Agent": "HomepageCitationSync/1.0"})
    try:
        with urlopen(request, timeout=25) as response:
            source = response.read()
    except HTTPError as error:
        if error.code == 429:
            stop_sync("Google Scholar rate limited this request (HTTP 429).")
        stop_sync(f"Google Scholar returned HTTP {error.code}.")
    except (URLError, TimeoutError, ConnectionError):
        stop_sync("The runner could not connect to Google Scholar or the request timed out.")
    try:
        data = parse_profile(source, scholar_id)
    except (ValueError, ParserError):
        stop_sync("The response did not contain a verifiable profile and all-time citation total.")
    if data["citedby"] == 0 and previous["citedby"] > 0:
        stop_sync("Google Scholar unexpectedly returned zero citations.")

    folder = Path(os.getenv("SCHOLAR_OUTPUT", "results"))
    folder.mkdir(parents=True, exist_ok=True)
    badge = {"schemaVersion": 1, "label": "citations", "message": str(data["citedby"])}
    for name, contents in (("gs_data", data), ("gs_data_shieldsio", badge)):
        (folder / (name + ".json")).write_text(
            json.dumps(contents, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
    print(f"Google Scholar: {data['citedby']} citations at {data['updated']}")


if __name__ == "__main__":
    main()
