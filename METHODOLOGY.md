# METHODOLOGY — news-image-20261204 (morning v1)

Front page "THE WORLD TODAY — Friday 4 December 2026", drawn with
`build_frontpage.py` (Python 3 + Pillow, no network) and copied to
`/output/entry.png` by `main.ts` (Node 22 stdlib). Built the morning of
Fri 4 Dec 2026 (WAT), so the day was still developing: a v2 in the
evening can add the US jobs report (due 14:30 WAT) and any afternoon
developments.

## Lead list (all first reported Friday 4 December 2026)

Winner-study method: consensus top stories of the day, final numbers,
#1 story in a double-wide hero slot with its chart, stat strip under
the masthead, WHY IT MATTERS under every lead, repeats/previews demoted
to ALSO.

1. **SEOUL — KOSPI plunges 5.01% (hero).** KOSPI closed 5,241.55,
   down 276.72 pts (-5.01%), ending a six-day winning streak, on
   reports OpenAI is missing revenue targets. Sell-side sidecar
   triggered 14:43 KST, halting program selling 5 minutes; KOSDAQ
   -5.92% to 711.39, sidecar 14:13; first simultaneous sidecars in
   10 sessions. Open 5,619.51 (+1.83%). Sources: Yonhap (Dec 4),
   Korea Times (Dec 4), Seoul Economic Daily (Dec 4).
2. **NEW DELHI — RBI hikes 50bp to 6.00%.** MPC voted 5-1 (Nagesh
   Kumar wanted 25bp) to raise the repo rate 5.50% -> 6.00%, biggest
   single-meeting hike in over four years; SDF 5.75%, MSF/Bank Rate
   6.25%; stance "calibrated tightening"; October retail inflation
   6.09% breached the 6% upper tolerance; FY27 GDP forecast raised
   7.1% -> 7.5%. Announced ~10:00 IST Dec 4 by Gov. Sanjay Malhotra.
   Sources: RBI press release (Dec 4), The Hindu, Economic Times.
3. **MANILA — Duterte takes the stand.** VP Sara Duterte testified
   for the first time in her Senate impeachment trial, Day 49, over
   P817.9m of allegedly unexplained wealth (Article II, the single
   remaining charge); verdict due before Congress adjourns Dec 18.
   Her father Rodrigo is on trial day 5 at the ICC the same day.
   Sources: GMA, ABS-CBN, Philstar, Nikkei Asia (Dec 4).
4. **PYONGYANG — Kim home at dawn.** Kim Jong Un crossed back into
   North Korea at dawn aboard his private train after his first state
   visit to China (7th China trip): talks with Xi Jinping Tue,
   Tianjin port and Haihe Dairy smart factory tours Thu. Sources:
   KCNA via Korea Herald, Reuters, CNA (Dec 4).
5. **KYIV — Day of Mourning.** Kyiv marks Dec 4 a Day of Mourning
   for the 13 killed in Russian strikes on Dec 2-3 (five at the Oasis
   mall, Obolon); flags at half-mast, entertainment banned. Sources:
   Kyiv Independent, UNN, UA.NEWS (Dec 4).
6. **ROME — Italy stops for 24 hours.** General strike by grassroots
   unions (CUB, SGB, SI Cobas; CGIL/CISL/UIL not taking part): flights
   00:00-23:59, only protected 07:00-10:00 and 18:00-21:00 bands run;
   trains cut to 21:00; ~70,000 air passengers affected (AirHelp).
   Sources: traveltourister (Dec 4), airspacetimes (Dec 4).

Stat strip: KOSPI -5.01% · RBI 6.00% · 13 Kyiv dead · 70,000 Italy
flyers · P817.9m Duterte charge.

## ALSO strip (demoted — repeats / Dec 3 / previews)

- HORMUZ: Tehran's tanker-mine claims reach 5 in two days, still
  unconfirmed, no ship named — the IRGC statement was first reported
  Dec 3 (Reuters, Dec 3), not Dec 4. Labelled Dec 3 on the page.
- EL NIÑO: strongest on record, WMO — announced Thu Dec 3 (Geneva),
  not Dec 4. Labelled Dec 3 on the page.
- US JOBS REPORT: due later today (14:30 WAT) — a preview, not a
  result; v2 material.

## DATE CHECK — excluded as not Dec 4

- Kyiv Oasis mall strike itself (Dec 3), 5 killed 31 injured.
- Riyadh Houthi missile intercept + 4 Syrian officers killed at a
  Saudi camp (Dec 3) — Dec 3's hero story, not Dec 4's.
- Hormuz mine claims (Dec 3), El Niño WMO announcement (Dec 3).
- RBI decision was announced Dec 4 ~10:00 IST — in scope (first
  reported Dec 4). KOSPI close Dec 4 15:30 KST — in scope.

## Build notes

- `build_frontpage.py` written fresh in-session, revised 3 times
  (italic font fix, full layout rework after overflow, final trim).
- `main.ts` written fresh in-session, revised once (IEND completeness
  check). Two runs write identical bytes (sha256 verified).
- entry.png: 1024x1024, 177,081 bytes (< 1 MiB). Checked at full size
  and at 300px: masthead, stat strip, hero headline and lead headlines
  legible at 300px.
- Chart honesty: the hero chart plots only two real points (open
  5,619.51, close 5,241.55) plus the 14:43 sidecar annotation; no
  intraday points were invented.
