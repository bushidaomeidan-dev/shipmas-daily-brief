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

## Prior work disclosure

This project productizes my earlier **news-poster-generator** (built before the
event for a make.fun contest): the headline-selection and poster-layout idea is
the starting point. Everything in this repo from Day 0 onward — the daily-brief
format, sourced-figure rule, bilingual rendering, archive, and generator — is
new work done during Merry Shipmas, and is what should be judged.

## Feedback

Real feedback wanted: what's useless, what's missing, what's ugly.
Open an issue — fixes ship daily during the event.
