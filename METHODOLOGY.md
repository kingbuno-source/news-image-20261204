# METHODOLOGY — news-image-20261204 (v2 evening iterate)

## What this is

A one-page newspaper front page, "THE WORLD TODAY — Friday 4 December 2026",
summing up 4 December 2026's world news in a single 1024×1024 PNG.
Built by `build_frontpage.py` (Python 3 + Pillow, no network) and copied to
the output by `main.ts` (Node 22 stdlib, byte-for-byte, after PNG checks).

v2 is a resubmit of the morning entry with the day's FINAL numbers. The
lead set is the same ten stories; figures were re-checked against the final
reported values before the evening build (notably the Papua toll, confirmed
at 64 on Friday after earlier reports said 62).

## Date check — what was excluded as not Dec 4

These were reported on Dec 3, or began Dec 3, and were kept out of the ten
leads:

- Kyiv Oasis mall strike itself (Dec 3). Only the Dec 4 Day of Mourning for
  its victims is a lead.
- Riyadh Houthi missile intercept and 4 Syrian officers killed at a Saudi
  camp (Dec 3).
- Trump pardons/commutations — signed Dec 3. Listed only in the ALSO strip,
  labelled "signed Dec 3".
- El Niño strongest on record, WMO announcement (Dec 3). ALSO strip only,
  labelled "announced Dec 3".
- Hormuz mine claims — began Dec 3. Only the Dec 4 update (Iran says
  3 tankers hit mines since Thursday night) is in the ALSO strip, labelled
  as a Dec 4 update with "claims began Dec 3", and flagged as still
  unconfirmed with no ship named.

## The ten leads (all first reported Friday 4 December 2026)

1. **SEOUL (hero) — KOSPI plunges 5.01%.** KOSPI closed 5,241.55, down
   276.72 pts (-5.01%), ending a six-day winning streak, on reports OpenAI
   is missing revenue targets. Sell-side sidecar 14:43 KST halted program
   selling for 5 min; KOSDAQ -5.92% to 711.39; first simultaneous sidecars
   in 10 sessions. Open 5,619.51 (+1.83%). Sources: Yonhap, Korea Times,
   Seoul Economic Daily.
2. **WASHINGTON — US jobs shock: payrolls -6,000, jobless 4.0%.** The US
   shed 6,000 jobs in November (vs ~90,000 expected); unemployment fell to
   4.0%, lowest since Jan 2025, as the labour force shrank 178,000. Sept
   revised +60K to +3K; Oct +165K to +144K (two-month revision -78K).
   Participation 61.8%. Wages +0.2% to $38.10. Jobless claims 181,000,
   lowest since May 1969. Fed decides Dec 9. Sources: BLS, Reuters.
3. **NEW DELHI — RBI hikes 50bp to 6.00%.** MPC voted 5-1 to raise the repo
   rate 5.50% to 6.00%, biggest single-meeting hike in 4+ years; SDF 5.75%,
   MSF/Bank Rate 6.25%; Oct inflation 6.09% breached the 6% tolerance;
   FY27 GDP forecast raised 7.1% to 7.5%. Sources: RBI, The Hindu,
   Economic Times.
4. **MANILA — Duterte takes the stand.** VP Sara Duterte testified for the
   first time in her impeachment trial, Day 49, over P817.9m unexplained
   wealth (Article II, single remaining charge); she said she "did not
   knowingly or maliciously disobey the Constitution"; alleged budget
   promises for yes votes; verdict due before Dec 18. Sources: GMA,
   ABS-CBN, Philstar, Inquirer.
5. **PAPUA — 64 dead as riots toll confirmed.** Police confirmed 64 dead,
   69 injured, 11,100+ displaced in Papua riots (Dec 1-2), after a Kendari
   dormitory attack and false reports 18 students were killed; Wamena
   39 dead; 1,900 extra officers deployed. (Toll announced Dec 4; earlier
   Friday reports said 62.) Sources: Reuters, VnExpress, Straits Times,
   CNA.
6. **SAROV — 5 killed in blast at Russia's nuclear arms centre.** A
   gunpowder charge self-detonated at a conventional munitions workshop in
   the closed city of Sarov (Arzamas-16), killing 5; fire contained, no
   nuclear risk, radiation normal. (Blast Thu evening, reported Fri Dec 4.)
   Sources: Reuters, WSJ, Al Jazeera, CNN, TASS.
7. **SYDNEY — Woolworths hack hits 14M.** Woolworths disclosed a cyber
   incident exposing a database of ~14M Australian member/customer records
   (names, DOB, address, email, phone, Rewards card); no cards, bank
   details or passwords; Everyday Rewards app restricted; ACSC + OAIC
   notified; third major Australian hack disclosed Dec 4. Sources: Reuters,
   BleepingComputer, CNA.
8. **PYONGYANG — Kim home at dawn.** Kim Jong Un crossed back into North
   Korea at dawn after his first state visit to China (7th China trip):
   Xi talks Tue, Tianjin port + dairy factory tours Thu. Sources: KCNA via
   Korea Herald, Reuters, CNA.
9. **KYIV — Day of Mourning.** Kyiv marked Dec 4 a Day of Mourning for the
   13 killed in Russian strikes Dec 2-3; flags half-mast, entertainment
   banned. Sources: Kyiv Independent, UNN.
10. **ROME — Italy stops for 24 hours.** 24-hour general strike by
    grassroots unions; flights 00:00-23:59 (protected bands 07:00-10:00,
    18:00-21:00), trains cut to 21:00; ~70,000 air passengers affected.
    Sources: per brief.

On-page copy is shortened to fit the layout (e.g. the Duterte quote is
paraphrased on the page; the exact quote is recorded here). No number on
the page differs from the figures above. Where the page omits a detail for
space (e.g. the Rome ~70,000 passengers, the US participation rate and
wage figures, the RBI SDF/MSF rates), the full figure is recorded here.

## Stat strip

KOSPI -5.01% · US jobs -6K · RBI 6.00% · Papua 64 dead · Woolworths 14M ·
Duterte P817.9m — the six biggest numbers of the day, one per lead where
possible.

## ALSO strip (demoted, dates labelled honestly)

- SYDNEY 40°C: warmest night in ~10 years (25.5°C min), 40°C day, total
  fire bans (Dec 4).
- HORMUZ: Iran says 3 tankers hit mines since Thu night — still
  unconfirmed, no ship named (Dec 4 update; claims began Dec 3).
- TRUMP signs 63 pardons/commutations (signed Dec 3).
- EL NIÑO strongest on record, WMO (announced Dec 3).

## Chart honesty

The hero chart plots ONLY the two real KOSPI points: open 5,619.51 and
close 5,241.55, joined by a straight line. No intraday points are invented.
The 14:43 KST sidecar annotation is text under the chart, not a plotted
point. The value axis is scaled 5,100–5,700 so both points and their
labels sit clear of the line.

## Build, determinism and checks

- `python3 build_frontpage.py` renders `entry.png` (1024×1024, RGB).
  Fixed layout, fixed fonts, no timestamps, no network, no randomness —
  two runs write identical bytes (verified by sha256).
- Fonts: DejaVu Sans / DejaVu Sans Bold only. No italic (it rendered badly
  in v1); emphasis uses bold and red instead.
- Legibility gate: rendered and viewed at full size and at 300px wide;
  masthead, stat strip, hero headline and every lead headline stay legible
  at 300px. Three revisions in-session: (1) fixed lead-row overlap by
  trimming bodies and shrinking the hero; (2) fixed the hero chart labels
  colliding with the line and the clipped footer; (3) re-scaled the chart
  so all labels sit clear of the plotted line.
- `main.ts` checks PNG magic, IEND, the 1 MiB size cap and the 1024×1024
  dimension cap before copying `entry.png` to `/output/entry.png`
  byte-for-byte.
- Final render: 1024×1024, 180,743 bytes (under the 1 MiB cap).
