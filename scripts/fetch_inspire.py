#!/usr/bin/env python3
"""Fetch my papers from INSPIRE and write _data/inspire.json for the Publications page.

Run by the deploy workflow on every push and once a day. The file is only
rewritten when its content changes. If INSPIRE fails or returns something
unexpected, the script exits with an error and leaves the existing file alone,
so the site keeps the last good list.

Which collaboration papers appear, and the contribution notes, are set in
_data/publications.yml.
"""

import json
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

AUTHOR_BAI = "Thomas.C.K.Ng.1"
# Papers with more authors than this, or with a collaboration, count as collaboration papers.
LARGE_AUTHOR_LIST = 50
OUTPUT = Path(__file__).resolve().parent.parent / "_data" / "inspire.json"

FIELDS = [
    "control_number",
    "titles",
    "authors.full_name",
    "authors.ids",
    "author_count",
    "collaborations",
    "publication_info",
    "arxiv_eprints",
    "dois",
    "preprint_date",
    "earliest_date",
]


def fetch():
    query = urllib.parse.urlencode(
        {
            "q": f"a {AUTHOR_BAI}",
            "size": 500,
            "sort": "mostrecent",
            "fields": ",".join(FIELDS),
        }
    )
    url = f"https://inspirehep.net/api/literature?{query}"
    request = urllib.request.Request(url, headers={"Accept": "application/json"})
    with urllib.request.urlopen(request, timeout=120) as response:
        data = json.load(response)
    hits = data["hits"]["hits"]
    total = data["hits"]["total"]
    if total == 0 or len(hits) != total:
        sys.exit(f"INSPIRE returned {len(hits)} of {total} records; keeping the existing file.")
    return [hit["metadata"] for hit in hits]


def short_name(full_name):
    """'Ng, Thomas C.K.' -> 'T. C. K. Ng'."""
    if "," not in full_name:
        return full_name
    last, first = (part.strip() for part in full_name.split(",", 1))
    initials = []
    for token in re.split(r"[\s.]+", first):
        if not token:
            continue
        initials.append("-".join(piece[0] + "." for piece in token.split("-") if piece))
    return " ".join(initials + [last])


def is_me(author):
    # Fall back to the name in case INSPIRE has not linked a record to my profile.
    return any(i.get("value") == AUTHOR_BAI for i in author.get("ids", [])) or author.get(
        "full_name", ""
    ).replace(" ", "") in {"Ng,ThomasC.K.", "Ng,ChiKit"}


def journal(record):
    for info in record.get("publication_info", []):
        title = info.get("journal_title")
        if not title:
            continue
        title = re.sub(r"\.(?=\S)", ". ", title)
        text = title
        if info.get("journal_volume"):
            text += f" {info['journal_volume']}"
        page = info.get("artid") or info.get("page_start")
        if page:
            text += f", {page}"
        return text
    return None


def journal_year(record):
    for info in record.get("publication_info", []):
        if info.get("journal_title") and info.get("year"):
            return info["year"]
    return None


def collaboration_label(record):
    names = [c["value"] for c in record.get("collaborations", [])]
    names = ["Virgo" if n.upper() == "VIRGO" else n for n in names]
    if not names:
        return None
    if len(names) == 1:
        return f"{names[0]} Collaboration"
    return ", ".join(names[:-1]) + f" and {names[-1]} Collaborations"


def simplify(record):
    authors = record.get("authors", [])
    position = next((i + 1 for i, a in enumerate(authors) if is_me(a)), None)
    collaboration = bool(record.get("collaborations")) or record.get("author_count", 0) > LARGE_AUTHOR_LIST
    date = record.get("preprint_date") or record.get("earliest_date") or ""
    shown = [{"name": short_name(a["full_name"]), "me": is_me(a)} for a in authors[:3]]
    if position and position > 3:
        if position > 4:
            shown.append({"name": "…", "me": False})
        shown.append({"name": short_name(authors[position - 1]["full_name"]), "me": True})
    arxiv = (record.get("arxiv_eprints") or [{}])[0].get("value")
    doi = (record.get("dois") or [{}])[0].get("value")
    return {
        "id": record["control_number"],
        "title": record["titles"][0]["title"],
        "authors": shown,
        "et_al": record.get("author_count", len(authors)) > len([a for a in shown if a["name"] != "…"]),
        "collaboration": collaboration_label(record),
        "position": position,
        "journal": journal(record),
        "year": str(journal_year(record) or date[:4]),
        "date": date,
        "arxiv": arxiv,
        "doi": doi,
    }


def main():
    papers = [simplify(r) for r in fetch()]
    papers.sort(key=lambda p: p["date"], reverse=True)
    own = [p for p in papers if not p["collaboration"] and p["position"] is not None]
    lead = [p for p in own if p["position"] == 1]
    # Second-author papers first, then the rest; newest first within each group.
    coauthor = [p for p in own if p["position"] == 2] + [p for p in own if p["position"] > 2]
    collaboration = [p for p in papers if p["collaboration"]]
    output = {
        "all_url": f"https://inspirehep.net/literature?q=a%20{AUTHOR_BAI}&sort=mostrecent",
        "collaboration_url": f"https://inspirehep.net/literature?q=a%20{AUTHOR_BAI}%20and%20ac%20%3E%20{LARGE_AUTHOR_LIST}&sort=mostrecent",
        "lead": lead,
        "coauthor": coauthor,
        "collaboration": collaboration,
    }
    text = json.dumps(output, indent=2, ensure_ascii=False, sort_keys=True) + "\n"
    if OUTPUT.exists() and OUTPUT.read_text(encoding="utf-8") == text:
        print(f"No change ({len(papers)} records).")
        return
    OUTPUT.write_text(text, encoding="utf-8")
    print(f"Updated {OUTPUT.name}: {len(lead)} lead, {len(coauthor)} co-authored, {len(collaboration)} collaboration.")


if __name__ == "__main__":
    main()
