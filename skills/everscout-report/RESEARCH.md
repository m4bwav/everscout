# Research: everscout-report

Findings that back [SKILL.md](SKILL.md). Changes they caused are logged in [CHANGELOG.md](CHANGELOG.md); procedural lessons live in [LEARNINGS.md](LEARNINGS.md); test runs and their evidence in [TESTS.md](TESTS.md); schedule and state in `evergreen.json`. Protocol: the installed evergreen plugin.

Topic: how to turn community monitoring into faithful trend reports and a sourced baseline study: horizon-scanning signal methods, radar formats, citation faithfulness. Tier `medium`. Last refresh 2026-10-30; next due in `evergreen.json`.

## Current understanding

- Signals and trends are different levels: a trend needs a cluster of three or more independent signals across two consecutive reports (IFTF; GO-Science Futures Toolkit).
- Magnitude times growth (Nesta) is the honest way to say hot, emerging or stabilising; hype-cycle stages are not (Dedehayir and Steinert 2016).
- The ThoughtWorks radar (quadrants, Adopt/Trial/Assess/Hold, new or moved, a rationale per blip) is the report's core table.
- AI citations fail often (Tow Center 2025: over 60 percent wrong; EBU/BBC 2025: 31 percent sourcing issues), so every external link must be held by a note, a snapshot or the source log (everscout.py lint).
- STORM's perspective-seeded outline, approved by the user before writing, is the shape of the baseline study.

The full evidence is in the repository's research notes: `ai-docs/research/2026-09-26-platform-access.md`, `2026-09-26-engagement-ethics.md`, `2026-09-26-prior-art.md`, `2026-09-26-sample-beats.md`.

## Open questions

- Should the radar's rings be proposed by the tally (thresholds) or only judged? 0.1.0 judges them with numbers beside.
- A span check for quotes once raw text is purged

## Search plan

Four tracks; every refresh runs at least one query on each, scoped to the period since the last refresh, with the year.

Subject:

- `horizon scanning weak signals method <year>`
- `technology radar format build your own <year>`
- `AI search citation accuracy study <year>`
- `STORM co-storm outline research agent <year>`

Tooling (skills, plugins, MCP servers for this job):

- `path:SKILL.md "reddit" OR "social listening" OR "community monitoring"` on GitHub code search, recently updated; skills.sh search for scout, monitor, digest
- `https://registry.modelcontextprotocol.io/v0/servers?search=reddit` and `?search=rss`
- last30days-skill releases (github.com/mvanhorn/last30days-skill) for ideas worth borrowing
- Supersession sweep: `"<tool>" deprecated OR archived <year>` for every tool named above

Most discussed:

- `hn.algolia.com/api/v1/search_by_date?query=reddit%20api` and `?query=social%20listening`
- `site:reddit.com/r/redditdev` newest posts (API and feed changes are announced there)

Practice:

- `"how I" "keep up with" <subject> reddit rss agent <year>`
- `netnography AI agent OR LLM <year>`

Testing:

- `"agent skill" evals trigger decoy <year>`; the evergreen plugin's protocol/TESTING.md

Best sources: the platforms' own docs and rules pages, r/redditdev, bsky.network docs, docs.joinmastodon.org, the HN guidelines, arXiv and ACM for the studies. Noisy: vendor blogs selling Reddit data access (read with care), SEO lists of "best subreddits".

## Findings log

### R-20261218-1 · 2026-12-18 · Practice: AI underrates fresh, local weak signals
- Summary: Singapore's Centre for Strategic Futures (Aug 2026) reports AI tends to underrate signals that are recent or localised, so it uses AI mainly to analyse human-found signals; BCG (2026) and the OECD/WEF maturity framing agree on a hybrid: automated breadth, human sensemaking. Supports the report's existing rule that new, single-source items get flagged rather than ranked down. Tooling and testing: nothing new.
- Track: practice (subject, tooling, testing quiet)
- Sources: https://www.csf.gov.sg/media-centre/honing-our-edge/, https://www.bcg.com/publications/2026/ai-transforming-strategic-foresight
- Magnitude: 0.2
- Applied: none (note)

### R-20261030-1 · 2026-10-30 · Quiet check: horizon scanning and radar methods unchanged

- Summary: subject: no new method since 2026-09-26; the Nesta agentic signal scout write-up (score then write, two agents) stays the closest practice reference and repeats that agent behaviour drift must be tracked. Tooling: last30days-skill v3.29 to v3.31 (2026-10-22 to 10-27) are lane fixes (YouTube, TikTok, GitHub metrics vs comments, undated web results kept); nothing to borrow for reports. Testing: nothing new. Reddit RSS still ends 2026-11-13 (the scan skill owns that).
- Track: subject, tooling
- Sources: https://www.nesta.org.uk/project-updates/failing-fast-with-ai-lessons-from-building-nestas-agentic-signal-scout/, https://github.com/mvanhorn/last30days-skill/releases/tag/v3.31.0
- Magnitude: 0.1
- applied: none (research only)

### R-20260927-1 · 2026-09-27 · Beat statistics
- Summary: a beat keeps a metric catalog (`metrics.md`) and an append-only long-form series (`DATA/stats/series.csv`); metrics are chosen from research questions (GQM), pass an actionability test (Lean Analytics), carry an Admiralty grade, and move candidate, active, archived with explicit thresholds; GDELT DOC 2.0 and Wikimedia pageviews are keyless series sources, Google Trends is scrape-only. Full note: `ai-docs/research/2026-09-27-beat-statistics.md`.
- Track: practice, tooling
- Sources: see the research note
- Magnitude: moderate (new capability)
- Applied: C-20260927-1

### R-20260926-1 · 2026-09-26 · Initial research
- Summary: four parallel research passes on 2026-09-26 (platform access with live endpoint checks; engagement ethics and platform rules; prior art in agents, social listening, horizon scanning and knowledge bases; three sample beats). Findings summarised above; full notes under `ai-docs/research/`.
- Track: subject, tooling, practice
- Sources: see the four research notes
- Magnitude: n/a (initial)
- Applied: C-20260926-1
