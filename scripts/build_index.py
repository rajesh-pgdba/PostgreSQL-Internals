#!/usr/bin/env python3
"""
Scan the pages/ folder and write pages.json, which the sidebar in index.html reads.

You normally don't run this yourself: the GitHub workflow runs it on every push.
Run it locally only to preview the site on your own machine:

    python3 scripts/build_index.py
    python3 -m http.server 8000      # then open http://localhost:8000

Rules:
  * Every .html file under pages/ becomes one tab.
  * The tab name is the page's <title>. Without one, the file name is used.
  * A subfolder becomes a group heading:  pages/postgres/x.html -> group "Postgres".
  * Files and folders are sorted by name, so prefix them to control order:
        01-intro.html, 02-setup.html ...  (the number is not shown in the tab name)
  * Files or folders starting with "_" or "." are skipped (drafts, assets).
"""
import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = ROOT / "pages"
OUT = ROOT / "pages.json"
TITLE_RE = re.compile(r"<title[^>]*>(.*?)</title>", re.IGNORECASE | re.DOTALL)


def nice(name: str) -> str:
    """'01-logical_replication' -> 'Logical replication'"""
    cleaned = re.sub(r"^\d+[-_. ]*", "", name).replace("-", " ").replace("_", " ").strip()
    cleaned = cleaned or name
    return cleaned[:1].upper() + cleaned[1:]


def title_of(path: Path) -> str:
    try:
        head = path.read_text(encoding="utf-8", errors="ignore")[:50000]
    except OSError:
        head = ""
    match = TITLE_RE.search(head)
    if match:
        title = html.unescape(re.sub(r"\s+", " ", match.group(1))).strip()
        if title:
            return title
    return nice(path.stem)


def main() -> None:
    files = []
    for f in PAGES.rglob("*.html"):
        rel = f.relative_to(PAGES)
        if any(part.startswith(("_", ".")) for part in rel.parts):
            continue
        files.append(rel)

    # Pages directly in pages/ come first, then one group per subfolder.
    files.sort(key=lambda r: (len(r.parts) > 1, [p.lower() for p in r.parts]))

    entries = []
    for rel in files:
        entries.append({
            "path": "pages/" + rel.as_posix(),
            "title": title_of(PAGES / rel),
            "group": nice(rel.parts[0]) if len(rel.parts) > 1 else "",
        })

    OUT.write_text(json.dumps({
        "generated": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "pages": entries,
    }, indent=2) + "\n", encoding="utf-8")
    print(f"pages.json: {len(entries)} page(s)")
    for e in entries:
        print(f"  [{e['group'] or '-'}] {e['title']}  ->  {e['path']}")


if __name__ == "__main__":
    main()
