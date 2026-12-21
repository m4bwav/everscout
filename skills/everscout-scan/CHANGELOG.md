# Changelog: everscout-scan

Every change to [SKILL.md](SKILL.md) and its companions, newest first, each with the reason. Reasons cite findings in [RESEARCH.md](RESEARCH.md) (`R-`), lessons in [LEARNINGS.md](LEARNINGS.md) (`L-`), and test runs in [TESTS.md](TESTS.md) (`T-`). State in `evergreen.json`.

### C-20261221-1 · 2026-12-21 · Reddit lane: feeds ended, archive down
- because: R-20261221-1, R-20261221-2
- files: SKILL.md (Step 1, Rules), references/procedure.md (section G), references/kb/platforms.md (synced)
- States that the feeds ended 2026-11-17 and that Arctic Shift is down, and what to do meanwhile. `fetch` with the default reader skips Reddit rows instead of pacing through 404s. Bluesky search row corrected. Plugin 0.20.1.

### C-20261215-1 · 2026-12-15 · hidden text in fetched items
- because: technique harvest (Dyad's issue sanitizer, clean room); an independent re-run of the PR
- files: SKILL.md (Rules)
- `fetch` and `thread` drop invisible characters and show tag-character text as `[hidden text: ...]`; an item with `hidden_chars` is treated as one that tried to instruct the agent.

### C-20261203-1 · 2026-12-03 · fetch --sort signal
- because: technique harvest (awesome-llm-apps always_on_hn_briefing_agent ranking idea, written fresh)
- files: SKILL.md (Step 1 fetch)
- `--sort signal` ranks by vocabulary, capped comments and points, decayed by the beat's half-life; default `recent` unchanged.

### C-20261127-1 · 2026-11-27 · Novelty gate and rubric on new-note
- because: L-novelty-gate (harvest improvements chain item 11: scans kept notes for stories the beat already held)
- files: SKILL.md (Step 3 triage), references/kb/SCHEMA.md (synced)
- `ES novel` before reading; `new-note --rubric`; exit 7 on a repeat or a zero fit or novelty.

### C-20261114-1 · 2026-11-14 · Description shortened to 761 chars (was 1,041)
- because: user request (Agent Skills spec limit of 1,024 chars)
- files: SKILL.md (description)
- Every trigger phrase kept; the source list is shorter (the body has the full list).

### C-20261109-H · 2026-11-09 · Technique harvest
- because: Mark's request (2026-11-09), after a Reddit post's GIF kit became a measured pixel-art plugin command
- files: SKILL.md (description, Step 4), references/kb/ (synced, new harvest.md)
- Step 4 runs a monthly harvest: top-of-month posts, scored top 20, per-candidate reproduce-and-measure subagents, build only what wins.

### C-20261103-S · 2026-11-03 · Docs and tutorial sweeps
- because: Mark's request (2026-11-03), from the comfyui-gen ComfyUI tutorials sweep
- files: SKILL.md (Step 2 searches), references/kb/ (synced: method.md sweep section, platforms.md path-filtered commit feeds)
- `sweep` rows in searches.md follow kb/method.md; the ai-video beat gains the ComfyUI tutorials index and feeds.

### C-20261102-D · 2026-11-02 · Discord through an invited bot
- because: Mark's request (2026-11-02); research `ai-docs/research/2026-11-02-discord-bot-access.md`, decision `ai-docs/decisions/2026-11-02-discord-bot-read-only.md`
- files: SKILL.md, references/kb/ (synced, new discord.md)
- Discord rows need DISCORD_BOT_TOKEN; skip on missing token, 401 or 403; spot reads via es_discord.py; the bot never posts.

### C-20261016-1 · 2026-10-16 · Reddit discovery without a listing, captures, fetchwright budget
- because: plan `ai-docs/plans/2026-10-16-reddit-discovery-after-arctic-shift.md` (user said build it, 2026-10-16); lane plan `2026-10-11-reddit-lane-after-rss.md` steps 3 and 4
- files: SKILL.md (Step 2, Output), references/procedure.md (new section G), references/kb/ (synced)
- Step 2 triages the `discover list` threads (pickup from other platforms during fetch, the agent's own web search, captures) by mentions then vocabulary, runs per-subreddit web searches only when no listing reads Reddit, stops fetchwright reads at the per-scan budget (exit 6) and turns the rest into at most five capture requests; `new-note --capture` writes a note from the user's saved page. The output reports the coverage line and the captures wanted.

### C-20261015-3 · 2026-10-15 · Reddit threads through fetchwright, opt-in
- because: user decision 2026-10-15 ("integrate it with everscout now"); decision record `ai-docs/decisions/2026-10-15-thread-reader-fetchwright.md`
- files: SKILL.md (Step 2)
- Step 2 says how to read a thread when the user chose fetchwright (`--thread-reader fetchwright` on `thread` and `new-note`), what such a thread lacks, and what exits 3 and 4 mean for the rest of the scan.

### C-20261015-2 · 2026-10-15 · stranded 2026-10-10 refresh merged
- because: R-20261010-1 to R-20261010-3 and C-20261010-1 to -3 sat uncommitted in a local clone; C-20261015-1 already cited R-20261010-1
- files: SKILL.md (Step 1, Rules), RESEARCH.md (Current understanding, Open questions)
- Step 1 keeps the Arctic Shift text and runs followups after the fetch. The Reddit rule and the open question now record the user's Arctic Shift choice instead of asking for it.

### C-20261015-1 · 2026-10-15 · Reddit through Arctic Shift
- because: user decision 2026-10-15 (Arctic Shift lane); Reddit RSS ends 2026-11-13 (R-20261010-1)
- files: SKILL.md (fetch step), references/kb/ (synced)
- The fetch step says Reddit comes from the Arctic Shift archive when `reddit.reader` is `arcticshift` (or `auto` from 2026-11-13), that its window ends 36 hours back, and that triage can rank Reddit items by their points and comments. Plugin 0.4.0.

### C-20261010-2 · 2026-10-10 · Reddit shutdown rule
- because: R-20261010-1, R-20261010-2
- files: SKILL.md (Rules), RESEARCH.md (Current understanding, Open questions, Search plan)
- added the Reddit RSS and API dates and the rule that the lane goes to the user's decision, never to undocumented endpoints or scrapers.

### C-20261010-3 · 2026-10-10 · injection eval case
- because: R-20261010-3
- files: evals/evals.json (action-2)
- a fixture post with an embedded instruction; the note must not obey or echo it.

### C-20261010-1 · 2026-10-10 · followups after fetch
- because: L `pacing-has-no-process-lock` (2026-10-10 update): running followups beside the fetch drew two Reddit 429s
- files: SKILL.md, references/procedure.md
- Step 1 now runs `ES followups` once the fetch finishes instead of alongside it.
### C-20261006-1 · 2026-10-06 · kb links point to this skill's own copies
- because: user request (list everscout in awesome-copilot; vally lint rejects links outside the skill folder)
- files: SKILL.md (links only), references/kb/ (generated by scripts/sync-skill-refs.py)
- `../../kb/X.md` links became `references/kb/X.md`. Wording and description unchanged. Plugin 0.3.3.

### C-20261003-1 · 2026-10-03 · directory wording
- because: the Claude plugin directory scanner reads "pass" before a code span as the pass password manager
- files: references/procedure.md
- reworded the `--title` and `--posted` instruction ("give" instead of "pass"). Meaning unchanged; description unchanged.

### C-20260927-3 · 2026-09-27 · pre-approved promotion
- because: the user can say yes before a candidate has its three points
- files: kb/stats.md, kb/SCHEMA.md, scripts/everscout.py
- `stats collect` promotes candidates pre-approved with `stats approve` once ready. Description unchanged. Plugin 0.3.2.

### C-20260927-2 · 2026-09-27 · GDELT cool-down
- because: GDELT kept refusing (429) for more than 10 minutes after a burst; ai-docs/solutions/2026-09-27-gdelt-rate-limit.md
- files: kb/stats.md, kb/platforms.md
- `stats collect` skips GDELT metrics during a cool-down after a refusal and reports `cooling`. Description unchanged. Plugin 0.3.1.

### C-20260927-1 · 2026-09-27 · Collect metrics after the tally
- because: user request (approved design), R-20260927-1, ai-docs/research/2026-09-27-beat-statistics.md section 5
- files: SKILL.md (step 3, output), kb/stats.md
- `ES stats collect` runs after `tally`; failures are recorded as gaps, not retried; the summary names values collected or failed. Description unchanged. Plugin 0.3.0.

### C-20260926-9 · 2026-09-26 · Description shortened (skill-tidy)
- because: skill-tidy lint ST005 (over 1,024 chars)
- files: SKILL.md (front matter only)
- 1096 to 949 chars; same trigger meanings (skill-tidy check OK), boundary sentence kept. Plugin 0.2.2; plugin eval trigger cases 12/12.

### C-20260926-1 · 2026-09-26 · Created as an evergreen unit
- because: user request (a topic-agnostic version of indie-ai-scout), R-20260926-1
- files: SKILL.md, references/, RESEARCH.md, LEARNINGS.md, TESTS.md, evals/evals.json, evergreen.json
- Initial version, generalised from indie-ai-scout 0.3.1's scout-scan skill. Tier `fast`, interval 14 days.
