"""Score verified takemakers; write out/ranked.csv and the 2-page PDF.

  python3 -m prospects.build
"""
import csv, html, json, subprocess
from pathlib import Path
from .model import score, tier, disqualify, is_warm

ROOT = Path(__file__).resolve().parent.parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
SEG = {"newsletter": "Newsletters", "podcast": "Podcasts", "fintwit": "Finance on X", "youtube": "YouTube",
       "vc-operator": "VCs & operators", "forecaster": "Forecasters", "sector-expert": "Sector experts"}
STATS = {}


def load():
    rows, seen = [], set()
    for f in sorted((ROOT / "data").glob("candidates*.jsonl")):
        for l in f.read_text().splitlines():
            if l.strip():
                c = json.loads(l)
                k = c["person"].lower()
                if k not in seen:
                    seen.add(k); rows.append(c)
    over = json.loads((ROOT / "data/overrides.json").read_text())
    excl = json.loads((ROOT / "data/exclusions.json").read_text())
    keep, dropped = [], []
    for c in rows:
        c.update(over.get(c["person"], {}))
        why = disqualify(c, excl)
        if why:
            dropped.append((c["person"], why)); continue
        c["score"] = score(c); c["tier"] = tier(c["score"])
        keep.append(c)
    keep.sort(key=lambda c: (-c["score"], -(c.get("audience") or 0)))
    STATS.update(verified=len(rows), kept=len(keep))
    return keep, dropped


def cut(t, n):
    t = (t or "").strip().rstrip(".")
    return t if len(t) <= n else t[:n].rsplit(" ", 1)[0].rstrip(",;:(") + "…"


def aud(n):
    if not n:
        return "audience n/a"
    return f"{n/1e6:.1f}M" if n >= 1e6 else f"{n/1e3:.0f}K" if n >= 1e3 else str(n)


def write_csv(keep):
    cols = ["tier", "score", "person", "handle_or_site", "segment", "what_they_write", "example_take", "investable",
            "audience", "audience_note", "cadence", "dated_calls", "conflict", "retail_overlap", "scoreboard_gap",
            "warm_path", "why_now", "first_note", "sources"]
    with open(ROOT / "out/ranked.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore"); w.writeheader()
        for c in keep:
            w.writerow({**c, "sources": " ".join(c.get("sources", []))})


def render(keep, top=20):
    e = html.escape
    pick = keep[:top]
    order = sorted(pick, key=lambda c: (c["segment"], -c["score"]))
    rows, last, n = [], None, 1
    for c in order:
        if c["segment"] != last:
            rows.append(f'<tr class="g"><td colspan="6">{e(SEG.get(c["segment"], c["segment"]))}</td></tr>'); last = c["segment"]
        warm = f'<br><span class="w">Warm: {e(cut(c["warm_path"], 70))}</span>' if is_warm(c.get("warm_path")) else ""
        rows.append(
            f'<tr><td class="n">{n}</td><td><b>{e(c["person"])}</b><br><span class="m">{e(cut(c["handle_or_site"], 34))}</span></td>'
            f'<td><b>{aud(c.get("audience"))}</b><br><span class="m">{e(c.get("cadence") or "")}</span></td>'
            f'<td>{e(cut(c["what_they_write"], 80))}<br><span class="st">Take: {e(cut(c.get("example_take"), 110))}</span>{warm}</td>'
            f'<td class="q">{e(cut(c["first_note"], 175))}</td><td class="s">{c["tier"]}<br>{c["score"]}</td></tr>')
        n += 1
    page = ((ROOT / "prospects/template.html").read_text()
            .replace("{{ROWS}}", "".join(rows)).replace("{{N}}", str(len(pick)))
            .replace("{{VERIFIED}}", str(STATS["verified"])).replace("{{GAP}}", str(sum(bool(c.get("scoreboard_gap")) for c in pick)))
            .replace("{{TOPA}}", str(sum(c["tier"] == "A" for c in pick))))
    (ROOT / "out/first30.html").write_text(page)
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={ROOT/'out/Supertake_First30Days.pdf'}", str(ROOT / "out/first30.html")],
                   check=True, capture_output=True)


if __name__ == "__main__":
    keep, dropped = load()
    write_csv(keep); render(keep)
    print(f"kept {len(keep)} (A={sum(c['tier']=='A' for c in keep)}, B={sum(c['tier']=='B' for c in keep)}), dropped {len(dropped)}")
    for n_, w in dropped:
        print(f"  dropped {n_}: {w}")
