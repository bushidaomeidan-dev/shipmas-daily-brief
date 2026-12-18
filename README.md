# Daily Brief — one page a day

Building in public for Merry Shipmas (Dec 13–20, 2026).
Live: https://bushidaomeidan-dev.github.io/shipmas-daily-brief/

A one-page daily brief: headlines with sources, one market line, EN/中文.
Every figure is sourced before it ships — no bare headlines, no full-text reprints,
only public headlines with links back to the source.

## How it works

`generate_brief.py` (stdlib-only Python) renders `index.html` plus a dated archive
copy under `briefs/YYYY-MM-DD.html` from a brief data dict. It runs standalone,
so the same script can execute unchanged in a sandbox/agent-cloud environment.

## Status

- Day 0 (Dec 10): repository and deployment pipeline.
- Day 1 (Dec 13): first real brief — market line + 5 sourced headlines, EN/中文,
  archive structure, feedback via GitHub issues.
- Day 2 (Dec 14): second daily brief archived at briefs/2026-12-14.html;
  EN draft by Gemini (free tier), figures and sources QC-checked before publishing.
- Day 3 (Dec 15): third daily brief at briefs/2026-12-15.html, plus the
  tester-feedback changes below (language toggle, freshness notice, sample
  screenshot, computed weekday, why-it-matters lines). Linked change marked
  in the event app the same day (Given 2/2, Received 2/2, Linked 1/1).
- Day 4 (Dec 16): fourth daily brief at briefs/2026-12-16.html; EN draft by
  Gemini (free tier), figures and sources QC-checked before publishing.
- Day 5 (Dec 17): fifth daily brief at briefs/2026-12-17.html; EN draft by
  Gemini (free tier), figures and sources QC-checked before publishing.
- Day 6 (Dec 18): sixth daily brief at briefs/2026-12-18.html; EN draft by
  Gemini (free tier), figures and sources QC-checked before publishing.

## Prior work disclosure

This project productizes my earlier **news-poster-generator** (built before the
event for a make.fun contest): the headline-selection and poster-layout idea is
the starting point. Everything in this repo from Day 0 onward — the daily-brief
format, sourced-figure rule, bilingual rendering, archive, and generator — is
new work done during Merry Shipmas, and is what should be judged.

## Feedback

Real feedback wanted: what's useless, what's missing, what's ugly.
Open an issue — fixes ship daily during the event.

## Changes from tester feedback

Feedback received Dec 13–14 (@liuliu, @pardhiv, @duc-34) turned into fixes:

- **Language toggle** — EN / 中文 / EN+中文 switch instead of stacked duplication
  (choice remembered; defaults to the browser language).
- **Freshness notice** — every page states when the next brief lands
  (~10:30 CST), and viewing an older edition shows a stale-edition banner.
- **Sample screenshot fallback** — if the live preview will not load, a sample
  brief is one tap away on the page, and below.

![Sample Daily Brief](sample-brief.png)
- **Weekday + toggle clarity** — date labels are computed from the brief date
  (a hand-written weekday shipped wrong once), and the language toggle now
  says the highlighted button is the language now showing.
- **Timestamp + why it matters** — each page states its edition/publish time,
  headlines can carry a one-line "why it matters", and the footer clarifies
  the market line is sourced figures, not a ranking or buy recommendation.
