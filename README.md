# supertake-prospects

Who should be [Supertake](https://supertake.com)'s first takemakers? A small, rerunnable model built for my general-interest application to Supertake (Siddhant Tiwary, [siddhanttiwary.com](https://siddhanttiwary.com)).

## The idea first

**A take is cheap to tweet and expensive to back.** Thousands of writers, podcasters and VCs publish investable theses every week, and nothing keeps score. Supertake turns a take into a live portfolio with a public record. So the best first takemakers already publish dated, investable calls to a big audience, and have no fund or license stopping them from running one in public.

**The test:** could this person's last five posts become a basket of stocks their audience would follow?

Why that test works:
1. **Cheap talk vs costly signals.** A post costs nothing, so readers can't tell skill from noise. A public portfolio with a running return is costly to fake, so the most skilled writers gain the most from being scored.
2. **Supply drives the network.** Followers come for takes; takes come from people who already have followers.
3. **Investability is the filter.** Takes must map to listed stocks today; crypto and prediction-market voices fit as those markets launch.
4. **Conflicts kill it.** Registered advisers, fund managers and sell-side analysts face limits on public calls; independent writers, operators and VCs don't.

## The model (out of 100, `prospects/model.py`)

| Factor | Points |
|---|---|
| Takes map cleanly to US stocks (partial 15) | 25 |
| Audience: 100K+ 20, 25K+ 15, 5K+ 10 | 20 |
| Publishes weekly (monthly 6) | 10 |
| Makes specific, dated calls | 10 |
| No fund, RIA or sell-side conflict ("possible" 5) | 10 |
| Audience overlaps retail / Robinhood / Coinbase | 10 |
| No public scoreboard of their calls yet | 10 |
| Warm path (USV, Coinbase, Anchor, Adjacent) | 5 |

A = 75+, B = 60-74. Disqualified: registered advisers/fund managers, takes that don't map to US stocks, Supertake's own team and backers.

## Results (2026-11-28)

26 public voices checked against their own recent posts, 25 ranked, 15 tier A.

| # | Person | Where | Segment | Audience | A recent take | Fit |
|---|---|---|---|---|---|---|
| 1 | Alex (host, Ticker Symbol: YOU) | youtube.com/@TickerSymbolYOU | youtube | 669K | Video 'Investors Are Panicking. I'm Buying These Stocks Now.' (about 2026-11-25) | A 95 |
| 2 | Doomberg (pseudonymous team) | newsletter.doomberg.com | newsletter | 407K | 'Recycle Bin' (2026-11-04): 'the US natural gas industry continues its relentles | A 95 |
| 3 | Michael Burry | michaeljburry.substack.com (Cassandra Un | newsletter | 366K | 'Portpourri November 25, 2026': 'Stocking Up, Shorting Less, Eyeing Future Oppor | A 90 |
| 4 | Dylan Patel | semianalysis.com | sector-expert | 180K | "We now believe that SpaceX may be the fastest datacenter builder in the world." | A 90 |
| 5 | Peter Zeihan | youtube.com/@ZeihanonGeopolitics / zeiha | youtube | 979K | Video 'The Great American Buildout' (about 2026-11-24); also 'Natural Gas Is a P | A 85 |
| 6 | Bertrand Seguin | appeconomyinsights.com (How They Make Mo | newsletter | 395K | '3 Market Trends to Watch in 2027' (2026-11-27): hyperscalers 'projected to spen | A 85 |
| 7 | Packy McCormick | notboring.co | vc-operator | 284K | "The more miraculous your technology, the more crucial your moats." (Of Miracles | A 85 |
| 8 | Tomasz Tunguz | tomtunguz.com | vc-operator | 150K | "Squeezing neoclouds hands that leverage right back to Google, Amazon, Microsoft | A 85 |
| 9 | Doug O'Laughlin | fabricatedknowledge.com | sector-expert | 95K | "Nvidia should buyback stock" (A quick take into earnings, May 19, 2026) | A 81 |
| 10 | Rihard Jarc | uncoveralpha.com (@RihardJarc) | newsletter | 20K | 'The Capital Wall' (2026-11-03): AI buildout's new bottleneck: 'Now the constrai | A 81 |
| 11 | Nate Silver | natesilver.net | forecaster | 385K | "But my impression is that the political world is under-reacting to the Nvidia s | A 80 |
| 12 | Josh Wolfe | x.com/wolfejosh | vc-operator | n/a | Low-probability, high-magnitude call: a 10-15% Nasdaq drop concentrated in the M | A 80 |
| 13 | Patrick Boyle | youtube.com/@PBoyle (Patrick Boyle On Fi | youtube | 1.4M | Video 'Nvidia Had No Plan B' (about 2026-11-16). | A 75 |
| 14 | Noah Smith | noahpinion.blog | newsletter | 470K | 'India is quietly doing great' (2026-11-11): 'I'm actually more bullish on India | A 75 |
| 15 | Byrne Hobart | thediff.co | vc-operator | 50K | "Past a certain point, an IPO is 20% contingent on market conditions and 80% a f | A 75 |
| 16 | Kyla Scanlon | kyla.substack.com | newsletter | 171K | 'The Ozempicization of the Economy' (2026-03-26): speculation and gambling are ' | B 71 |
| 17 | Ed Zitron | wheresyoured.at (Where's Your Ed At) / B | newsletter | 80K | 'The NVIDIA Bubble' (2026-11-17): argues Nvidia's growth was propped up by its o | B 70 |
| 18 | Rory Johnston | commoditycontext.com | sector-expert | 32K | "Inventories data leaned bearish" (Oil Context Weekly W47, Nov 20, 2026) | B 70 |
| 19 | Alex Kantrowitz | bigtechnology.com (Big Technology) | newsletter | 156K | 'Eight Thoughts On Anthropic's IPO' (2026-11-19): 'Anthropic correctly bet on en | B 65 |
| 20 | Benedict Evans | ben-evans.com | vc-operator | 150K | On foundation-model pricing: "At the moment, I think every dynamic we can see po | B 65 |
| 21 | Marc Rubinstein | netinterest.co (Net Interest) | newsletter | 107K | 'A Banker's Guide to Anthropic' (2026-11-13): 'Why the IPO is a credit event'. | B 65 |
| 22 | Azeem Azhar | exponentialview.co | newsletter | 169K | 'Jensen Huang and the future of the AI boom' (2026-11-12): 'Jensen has been the  | B 60 |
| 23 | Web Smith | 2pml.com | sector-expert | n/a | "Abercrombie made that trade knowingly and has been rewarded for it." (Deep Dive | B 60 |
| 24 | Elad Gil | blog.eladgil.com | vc-operator | n/a | "Founders running successful AI companies should all take a cold hard look at ex | C 52 |
| 25 | Luke Timmerman | timmermanreport.com | sector-expert | n/a | "Biotech IPO Scorecard: Triple the Action in 2026" (Oct 13, 2026) | C 50 |

Full rows with first notes and sources: [`out/ranked.csv`](out/ranked.csv). Two-page summary: [`out/Supertake_First30Days.pdf`](out/Supertake_First30Days.pdf).

**Honest caveats:** audience numbers are each page's own public count on 2026-11-28 (Substack subscribers, YouTube subscribers). "Possible" conflicts are flagged per row (e.g. research sold to hedge funds, a deregistered fund). Several post bodies are paywalled, so a few takes quote titles. Only public figures who publish under their name are included. Nothing has been sent to anyone.

## Pipeline

```
RESEARCH-BRIEF.md          what each research pass verifies, field by field
data/candidates_*.jsonl    one verified row per takemaker, with sources
python3 -m prospects.build -> out/ranked.csv, out/Supertake_First30Days.pdf
```
