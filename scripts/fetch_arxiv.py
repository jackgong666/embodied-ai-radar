"""Daily arXiv radar for embodied AI.

Pulls recent papers from arXiv for a set of tracked topics, de-duplicates
against data/seen.json, writes a dated digest to daily/YYYY/YYYY-MM-DD.md
and refreshes the "Latest" block in README.md.

Standard library only, so it runs on a bare GitHub Actions runner.
"""
from __future__ import annotations

import datetime as dt
import json
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SEEN_FILE = ROOT / "data" / "seen.json"
README = ROOT / "README.md"
API = "http://export.arxiv.org/api/query"
NS = {"a": "http://www.w3.org/2005/Atom"}
LOOKBACK_DAYS = 4          # arXiv batches by weekday; a small window catches weekends
PER_TOPIC = 60             # results requested per topic before filtering
MAX_PER_TOPIC_OUT = 8      # cap per topic in a single daily digest

# Topic -> arXiv query. Kept in cs.RO / cs.CV / cs.AI / cs.LG to stay on-topic.
TOPICS: dict[str, dict[str, str]] = {
    "grasping": {
        "title": "🤏 Grasping & Dexterous Manipulation",
        "query": '(abs:grasp OR abs:grasping OR abs:"dexterous manipulation" OR abs:AnyGrasp OR abs:"bin picking")',
    },
    "humanoid": {
        "title": "🦾 Humanoid Robots & Whole-Body Control",
        "query": '(abs:humanoid OR abs:"whole-body control" OR abs:"loco-manipulation" OR abs:"bipedal")',
    },
    "mobile": {
        "title": "🚚 Mobile Manipulation, AMR/AGV & Logistics",
        "query": '(abs:"mobile manipulation" OR abs:"mobile manipulator" OR abs:AGV OR abs:"autonomous mobile robot" OR abs:warehouse OR abs:intralogistics)',
    },
    "vla": {
        "title": "🧠 Robot Foundation Models & VLA",
        "query": '(abs:"vision-language-action" OR abs:VLA OR abs:"robot foundation model" OR abs:"diffusion policy" OR abs:"generalist robot policy")',
    },
}
CATS = "(cat:cs.RO OR cat:cs.CV OR cat:cs.AI OR cat:cs.LG)"


def fetch(query: str) -> list[dict]:
    params = {
        "search_query": f"{CATS} AND {query}",
        "sortBy": "submittedDate",
        "sortOrder": "descending",
        "max_results": str(PER_TOPIC),
    }
    url = f"{API}?{urllib.parse.urlencode(params)}"
    req = urllib.request.Request(url, headers={"User-Agent": "embodied-ai-radar/1.0"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                root = ET.fromstring(r.read())
            break
        except Exception as e:  # network hiccup: back off and retry
            print(f"  fetch failed ({e}), retry {attempt + 1}", file=sys.stderr)
            time.sleep(10 * (attempt + 1))
    else:
        return []

    out = []
    for e in root.findall("a:entry", NS):
        arxiv_id = e.findtext("a:id", "", NS).rsplit("/abs/", 1)[-1]
        base_id = re.sub(r"v\d+$", "", arxiv_id)
        out.append({
            "id": base_id,
            "title": " ".join(e.findtext("a:title", "", NS).split()),
            "summary": " ".join(e.findtext("a:summary", "", NS).split()),
            "authors": [a.findtext("a:name", "", NS) for a in e.findall("a:author", NS)],
            "published": e.findtext("a:published", "", NS)[:10],
            "url": f"https://arxiv.org/abs/{base_id}",
        })
    return out


def first_sentence(text: str, limit: int = 260) -> str:
    s = re.split(r"(?<=[.!?])\s+", text, maxsplit=1)[0]
    return s if len(s) <= limit else s[: limit - 1].rstrip() + "…"


def fmt_authors(authors: list[str]) -> str:
    return ", ".join(authors[:3]) + (" et al." if len(authors) > 3 else "")


def main() -> int:
    today = dt.datetime.now(dt.timezone.utc).date()
    cutoff = today - dt.timedelta(days=LOOKBACK_DAYS)
    seen: dict[str, str] = json.loads(SEEN_FILE.read_text("utf-8")) if SEEN_FILE.exists() else {}

    sections: dict[str, list[dict]] = {}
    claimed: set[str] = set()
    for key, t in TOPICS.items():
        print(f"Fetching {key}…")
        papers = fetch(t["query"])
        fresh = [
            p for p in papers
            if p["id"] not in seen and p["id"] not in claimed
            and dt.date.fromisoformat(p["published"]) >= cutoff
        ][:MAX_PER_TOPIC_OUT]
        claimed.update(p["id"] for p in fresh)
        if fresh:
            sections[key] = fresh
        time.sleep(3.5)  # arXiv API etiquette

    total = sum(len(v) for v in sections.values())
    if total == 0:
        print("No new papers today.")
        return 0

    lines = [
        f"# Embodied AI Radar — {today.isoformat()}",
        "",
        f"{total} new papers across {len(sections)} tracks. Auto-collected from arXiv; "
        "curated commentary lives in [`weekly/`](../../weekly/).",
        "",
    ]
    for key, papers in sections.items():
        lines += [f"## {TOPICS[key]['title']}", ""]
        for p in papers:
            lines.append(f"- **[{p['title']}]({p['url']})** — {fmt_authors(p['authors'])}  ")
            lines.append(f"  {first_sentence(p['summary'])}")
        lines.append("")

    out = ROOT / "daily" / str(today.year) / f"{today.isoformat()}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines), "utf-8")

    for papers in sections.values():
        for p in papers:
            seen[p["id"]] = today.isoformat()
    # keep the seen-set bounded (~1 year)
    horizon = (today - dt.timedelta(days=370)).isoformat()
    seen = {k: v for k, v in seen.items() if v >= horizon}
    SEEN_FILE.parent.mkdir(parents=True, exist_ok=True)
    SEEN_FILE.write_text(json.dumps(seen, indent=0, sort_keys=True), "utf-8")

    update_readme(today, sections, out.relative_to(ROOT).as_posix())
    print(f"Wrote {out} ({total} papers)")
    return 0


def update_readme(today: dt.date, sections: dict[str, list[dict]], rel: str) -> None:
    text = README.read_text("utf-8")
    picks = []
    for key, papers in sections.items():
        p = papers[0]
        picks.append(f"- {TOPICS[key]['title'].split(' ', 1)[0]} [{p['title']}]({p['url']})")
    block = "\n".join([
        "<!-- LATEST:START -->",
        f"**{today.isoformat()}** · [full daily digest]({rel})",
        "",
        *picks,
        "<!-- LATEST:END -->",
    ])
    text = re.sub(r"<!-- LATEST:START -->.*?<!-- LATEST:END -->", block, text, flags=re.S)
    README.write_text(text, "utf-8")


if __name__ == "__main__":
    sys.exit(main())
