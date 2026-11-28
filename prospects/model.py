"""The fit model: who should be Supertake's first takemakers.

THESIS: A take is cheap to tweet and expensive to back.
Thousands of writers, podcasters and VCs publish investable theses every week
("everyone will be on peptides"), but nothing keeps score. Supertake turns a
take into a live portfolio with a public record. So the best first takemakers
already publish dated, investable calls to a big audience, and have no fund or
license that stops them from running one in public.

TEST:   "Could this person's last five posts become a basket of stocks that
         their audience would follow?"

Why (economics, not vibes):
 1. Cheap talk vs costly signals. A post costs nothing, so audiences can't tell
    skill from noise. A public portfolio with a running return is a costly,
    verifiable signal: the best takemakers gain the most from being scored.
 2. Supply drives a two-sided network. Followers come for takes; takes come
    from people who already have followers. Recruiting 100 proven voices beats
    buying 100,000 cold signups.
 3. Investability is the filter. A take has to map to listed stocks
    (US equities today), so thematic, sector and macro writers fit; pure
    stock-pickers and crypto-only voices fit less until those markets launch.
 4. Conflicts kill it. Registered advisers, fund managers and sell-side
    analysts face compliance limits on public calls; independent writers,
    operators and VCs (who can't trade public themes with their fund) don't.

One JSON line per person in data/candidates_*.jsonl. Fields:
  person, handle_or_site, segment, what_they_write, example_take (quote + date),
  investable      "strong" (themes map cleanly to US stocks) | "partial" | "weak"
  audience        number (largest public count: subscribers/followers) or null
  audience_note   where the number comes from
  cadence         "weekly" | "monthly" | "rare"
  dated_calls     true if they make specific, dated predictions
  conflict        "none" | "possible" | "yes" (runs a public fund, RIA, sell-side)
  retail_overlap  true if their audience skews retail / Robinhood / Coinbase users
  scoreboard_gap  true if no public track record of their calls exists today
  warm_path       text or "" (real shared tie: USV, Coinbase, Anchor/Spotify, Adjacent...)
  why_now, first_note (<= 25 words), sources
"""

W = {
    "investable": {"strong": 25, "partial": 15, "weak": 5},
    "cadence": {"weekly": 10, "monthly": 6, "rare": 2},
    "conflict": {"none": 10, "possible": 5, "yes": 0},
}
WARM = 5   # max 100: investable 25 + audience 20 + cadence 10 + dated 10 + conflict 10 + retail 10 + gap 10 + warm 5
SEGMENTS = {"newsletter", "podcast", "fintwit", "youtube", "vc-operator", "forecaster", "sector-expert"}


def pts_audience(n):
    if not n:
        return 5
    return 20 if n >= 100_000 else 15 if n >= 25_000 else 10 if n >= 5_000 else 5


def score(c):
    s = W["investable"].get(c.get("investable"), 5)
    s += pts_audience(c.get("audience"))
    s += W["cadence"].get(c.get("cadence"), 2)
    s += 10 if c.get("dated_calls") else 0
    s += W["conflict"].get(c.get("conflict"), 5)
    s += 10 if c.get("retail_overlap") else 0
    s += 10 if c.get("scoreboard_gap") else 0
    s += WARM if is_warm(c.get("warm_path")) else 0
    return min(100, s)


def is_warm(text):
    t = (text or "").strip().lower()
    return bool(t) and not t.startswith("yc")


def tier(p):
    return "A" if p >= 75 else "B" if p >= 60 else "C"


def disqualify(c, excl):
    n = c.get("person", "").lower()
    for g, names in excl.items():
        if g.startswith("_"):
            continue
        if any(x.lower() == n for x in names):
            return f"excluded: {g}"
    if c.get("conflict") == "yes":
        return "compliance conflict (runs a fund / RIA / sell-side)"
    if c.get("investable") == "weak":
        return "takes don't map to US stocks"
    if not c.get("sources"):
        return "no source"
    return ""
