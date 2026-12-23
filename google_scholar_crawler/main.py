"""Save the verified all-time citation total for one public Scholar profile."""
import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import parse_qs, urlencode, urlsplit
from urllib.request import Request, urlopen

from lxml import html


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
        raise ValueError("GOOGLE_SCHOLAR_ID does not match the homepage profile.")
    query = urlencode({"user": scholar_id, "hl": "en"})
    request = Request("https://scholar.google.com/citations?" + query,
                      headers={"User-Agent": "HomepageCitationSync/1.0"})
    try:
        with urlopen(request, timeout=25) as response:
            data = parse_profile(response.read(), scholar_id)
    except HTTPError as error:
        raise SystemExit(f"Scholar returned HTTP {error.code}. Keeping the previous total until the next run.") from error
    if data["citedby"] == 0 and previous["citedby"] > 0:
        raise ValueError("Unexpected zero citations. Keeping the previous count.")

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
