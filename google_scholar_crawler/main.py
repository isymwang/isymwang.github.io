"""Read public Google Scholar citation counts and publish only the fields the site uses."""
import json
import os
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import parse_qs, urlencode, urlsplit
from urllib.request import urlopen

from lxml import html


def count(text):
    return int(text.strip().replace(",", "") or "0")


def parse_profile(source, scholar_id):
    page = html.fromstring(source)
    totals = page.xpath('//*[@id="gsc_rsb_st"]//td[@class="gsc_rsb_std"]')
    rows = page.xpath('//tr[@class="gsc_a_tr"]')
    if not totals or not totals[0].text_content().strip() or not rows:
        raise ValueError("Scholar profile unavailable or incomplete, keeping the last snapshot")

    publications = {}
    for row in rows:
        title = row.xpath('.//a[@class="gsc_a_at"]')[0]
        params = parse_qs(urlsplit(title.get("href")).query)
        key = params["citation_for_view"][0]
        if not key.startswith(scholar_id + ":"):
            raise ValueError("Unexpected Scholar profile")
        cited = row.xpath('.//td[@class="gsc_a_c"]/a')[0]
        publications[key] = {
            "bib": {"title": title.text_content().strip()},
            "num_citations": count(cited.text_content()),
        }

    return {
        "scholar_id": scholar_id,
        "updated": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "citedby": count(totals[0].text_content()),
        "publications": publications,
    }


def main():
    scholar_id = os.getenv("GOOGLE_SCHOLAR_ID", "").strip() or "By3TYSwAAAAJ"
    query = urlencode({"user": scholar_id, "hl": "en", "pagesize": 100})
    with urlopen("https://scholar.google.com/citations?" + query, timeout=25) as response:
        source = response.read().decode(response.headers.get_content_charset() or "utf-8")
    data = parse_profile(source, scholar_id)
    folder = Path(os.getenv("SCHOLAR_OUTPUT", "results"))
    folder.mkdir(parents=True, exist_ok=True)
    badge = {"schemaVersion": 1, "label": "citations", "message": str(data["citedby"])}
    for name, contents in (("gs_data", data), ("gs_data_shieldsio", badge)):
        (folder / (name + ".json")).write_text(
            json.dumps(contents, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
    print(f"{data['citedby']} citations, {len(data['publications'])} publications")


if __name__ == "__main__":
    main()
