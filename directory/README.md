# everscout (directory edition)

Skills, the knowledge base and the starter beats only. The standard-library
CLI (`scripts/everscout.py`) that fetches feeds, tallies signals and lints
notes, plus tests and evals, lives in the full repository:
https://github.com/m4bwav/everscout. Where a skill runs `everscout.py`, clone
that repository and run it from there.

# everscout

![A scout with binoculars on a hilltop at sunrise overlooking a valley of many small glowing village squares, a field notebook in hand](https://raw.githubusercontent.com/m4bwav/everscout/main/.github/images/banner.jpg)

Name a subject and get a scout for it. Everscout keeps up with any subject by reading the communities where people make and discuss it, and asks the makers themselves when they're happy to talk.

Say "set up a scout for vintage synth restoration" (or container gardening, or Formula 1 aerodynamics). The everscout-beat skill asks you up to three questions: what's in scope, what you want to learn, and whether you want to talk to makers. Then it researches where that subject lives online, fetches every candidate community and feed to check it's real and active, and writes the scout, called a **beat**. You can have as many beats as you like.

A beat covers one subject: AI video, global economics, down-tempo music, whatever you follow. Everscout reads that beat's subreddits, forums, Hacker News, Bluesky, Mastodon, Lemmy, newsletters, YouTube channels, GitHub releases, arXiv and Hugging Face at each platform's polite pace. It writes one short paraphrased note per thread worth keeping and counts the tools, models, artists or indicators those notes name. From that it writes a monthly radar of what is new, rising and fading, and a sourced history-and-guide for the subject. When a maker posts their work, it drafts a question in your voice. You approve it and paste it yourself. And you can interrogate it like a reporter on the beat: ask it anything about the subject, and it answers from what it has already read, fills the gaps from the beat's communities and the web, and tells you what it saw before, what it just found, where sources disagree and how sure it is.

It is an agent plugin: five skills, a standard-library Python CLI and a markdown knowledge base. The skills are evergreen units, so their research refreshes on a schedule instead of going stale.

## The six skills

| skill | does | say |
|---|---|---|
| everscout-beat | defines a subject: scope, research questions, a verified watch list, an entity vocabulary with aliases, a question bank, web searches, a study outline, and the metrics to track | "set up a scout for AI video", "add r/X to my beat", "check my sources" |
| everscout-scan | fetches, triages, writes notes, collects replies from makers you asked, retallies the signals, collects the metrics | "scan", "catch me up on economics", "any replies?" |
| everscout-engage | finds a fresh post where nobody has asked about the process, drafts a question, checks the pace and the community's rules, hands the text to you to paste, records it | "find a post to ask", "thank them for the answer" |
| everscout-report | radar report, weekly digest, or the baseline study, every claim linked to a note and every link checked; the radar reviews the metrics and charts them | "write the radar", "what's rising", "build the study" |
| everscout-ask | answers any question about a beat's subject: recalls the notes, grades whether they are enough and fresh, researches the gaps, answers with sources, confidence and unknowns, and saves the answer for next time; number questions start from the metrics | "ask my tech-hiring scout...", "what are people saying about X", "brief me on Y" |
| everscout-library | keeps the beat's books in three tiers (the canon, the important recent ones, new releases found through Open Library), each with evidence, and distils a book you provide (read with [readwright](https://github.com/m4bwav/readwright)) into the beat's files, a book note and the skills the beat feeds | "key books on my beat", "any new books on economics?", "read this book into my scout" |

## Starter beats

The starter beats are examples of what a generated beat looks like, and a quick start if one happens to be your subject. `beats/ai-video` (a maker community, open about AI), `beats/global-economics` (analysts and data, strict forums), `beats/downtempo` (musicians, hostile to AI music), `beats/tech-hiring` (candidates, hiring managers and labour data; built from scratch by everscout-beat on 2026-09-26 as a test) and `beats/personal-sites` (how tech and design people build their own websites and blogs; added 2026-09-27) were picked because they differ, and their sources were checked on the day they were added. Three more follow tools and craft: `beats/ai-voice` (speech, voice design and cloning), `beats/ai-sfx` (sound effects, from models and from code) and `beats/procgen` (procedural generation for games and art). `beats/_template` is what `beat-new` copies. Copy a starter beat into your private beats folder to make it yours; a private beat shadows a built-in one with the same name.

## Where your data lives

Nothing personal goes in this repository. `python scripts/everscout.py where` prints the paths.

- `~/.everscout/config.json`: your contact for the User-Agent, your Reddit name, paths, pace overrides. Start from `everscout.config.example.json`.
- `~/.everscout/voice.md`: how you write and what is true about you, so drafts sound like you and never invent a persona. Start from `kb/voice-template.md`.
- `~/.everscout/beats/`: your private beats.
- Data folder per beat (`data_root/<slug>` or a path per beat): notes, reports, study, signals, your journal and feedback. It works fine inside an Obsidian vault or a private git repo.
- One engagement ledger for all beats, because pacing belongs to your account and not to a subject.
- A local cache, purged after 48 hours.

## How it reads

Feeds and documented public endpoints only, no keys needed:

| kind | example `source` |
|---|---|
| reddit | `r/aivideo` (Reddit ended its logged-out feeds on 2026-11-17, so these rows are skipped unless you opt in with `reddit.reader` in config to the Arctic Shift archive, a third-party copy of Reddit with grey legal footing, down since 2026-12-17: see `kb/platforms.md`). Threads can also be read, opt-in, through the separate [fetchwright](https://github.com/m4bwav/fetchwright) plugin with your own Gemini key (`reddit.thread_reader: fetchwright` or `thread --thread-reader fetchwright`) |
| hn | `"video generation"` (Algolia search) |
| bluesky | `@someone.bsky.social` or a feed generator `at://.../app.bsky.feed.generator/...` |
| mastodon | `#ambient@mastodon.social` or `@user@instance` |
| lemmy | `c/technology@lemmy.world` |
| discourse | `https://forum.example.org` |
| rss | any feed URL: Substack, Medium, WordPress, podcasts, arXiv category RSS |
| youtube | a channel id `UC...` |
| github | `owner/repo` (releases) |
| awesome | `owner/repo` of an awesome list, a GitHub page of curated links; the first read is the baseline, and after that only added entries show up |
| arxiv | an API query |
| huggingface | `models?pipeline_tag=text-to-video` |
| news | a Google News search |
| discord | `server-id/channel-id`, through your own bot (see below) |

Every request names everscout and your contact. Threads (post plus comments) can be read from Reddit, HN, Bluesky, Mastodon, Lemmy and Discourse. Discord is read only through your own free bot, in servers whose admins invited it, read-only (`scripts/es_discord.py`, setup in `kb/discord.md`). Invisible characters in fetched text are removed and hidden text is shown as such, so a post cannot carry instructions you would not see. X, Threads, Instagram, TikTok and Telegram aren't read at all, and neither is anything a platform forbids scraping (Bandcamp, for one). `kb/platforms.md` has what each platform allows as of 2026-09-26.

## How it engages

Everscout never posts. It drafts, you edit and approve the exact text, and you paste it. `draft-check` flags hypothetical questions, fishing for praise and rating scales before you see the draft. The ledger records every draft so the pace holds: an hour between comments, four a day per platform, one per community a day, never the same person twice. The full conduct code is `kb/conduct.md`. Its main lines:

- You're the author. No personas, no claims about you that your voice file doesn't support.
- Ask how something was made. Never ask "is this AI?"
- Where a community bans AI-written comments (Hacker News does), you get ideas, not a draft.
- Read the work, not the person. No profiling, no DMs, no links, no self-promotion.
- Thank people who answer.

The rules come from research into platform policies, the 2025 r/changemyview AI experiment, internet research ethics and studies of what gets answers. The research notes are in `ai-docs/research/`.

## The CLI

`python scripts/everscout.py <command>`. Python 3.9 or later, standard library only.

| command | does |
|---|---|
| `where [--beat]` | resolved paths |
| `beats`, `beat-new <slug> --title [--scope --question ... --feeds]`, `beat-check <slug>` | list, scaffold (a caller such as evergreen can seed the scope and research questions), validate beats |
| `leads --beat --since YYYY-MM-DD [--json]` | notes and reports since a date, newest first: leads for a caller's refresh to verify (evergreen reads these for a unit linked to a beat) |
| `sources --beat`, `probe --beat [--save]` | list sources; fetch each once and report which fail |
| `fetch --beat [--kinds] [--sources] [--listing new,top] [--max-age-days N] [--sort recent|signal] [--peek] [--json]` | fetch a beat's sources (paced, cached) and list new items; `--peek` reads without marking them seen; `--sort signal` ranks by vocabulary, capped comments and points, and age |
| `thread <url>` | a thread with comments |
| `search --kind reddit\|hn\|news\|arxiv --q ...` | search one platform |
| `new-note <url> --beat --note-kind [--capture FILE --title --posted] [--rubric ...] [--force]` | scaffold a note, prefilled with the vocabulary it finds; `--capture` writes it from a page the user saved; refuses (exit 7) an item the notes already cover or a rubric with fit or novelty 0 |
| `novel "<title or claim>" --beat [--json]` | ADD, MERGE or SKIP against the beat's notes, with the closest ones |
| `discover list\|add\|mark --beat` | Reddit threads found without a listing: links picked up from other sources during `fetch`, the agent's web search, captures wanted |
| `captures --beat` | files the user dropped in the beat's `captures/` inbox, with the thread URLs inside |
| `vocab-match --beat --text` | canonical entities named in a text |
| `validate`, `tally`, `index`, `lint` (each `--beat`) | check notes; recount signals; rebuild indexes; check report, study and answer links |
| `recall --beat --q "question" [--json]` | what the knowledge base holds on a question: ranked notes, answers, reports and study, plus the signals for the entities it names |
| `source-log <url> --beat` | record a web page actually read, so reports may cite it |
| `candidates --beat`, `questions --beat` | rank posts for a question; sample question seeds |
| `draft-check --text-file` | hypothetical questions, approval bait, surveys in a drafted comment; exit 1 on any |
| `engage-check`, `engage-record`, `engage-update`, `ledger`, `followups` | pace rules, the ledger, replies from the people asked |
| `retention`, `state --beat` | purge the cache; fetch state |
| `lit list\|check\|add\|new\|due\|pick\|ingest\|lint\|distill --beat` | the beat's books: tiers, validation, new releases from Open Library, research due, unread book files in a folder, distilling a provided book (see Books) |
| `stats list\|add\|collect\|review\|approve\|export --beat` | beat metrics: the catalog, collection (tallies, GDELT, Wikimedia pageviews, derived, manual), the lifecycle review, and a chart-ready CSV (see below) |

A record that is damaged (cut short, or changed by a spreadsheet) is never replaced: the command names the file and changes nothing. The wiki takes [a first beat](https://github.com/m4bwav/everscout/wiki/A-First-Beat) through these commands with their output, and lists [every command](https://github.com/m4bwav/everscout/wiki/Commands) by what you want to do.

## Books

Each beat can keep `literature.md`: a canon (the most important books of all time, rechecked yearly), recent (the last five years, quarterly) and latest (new releases, monthly), one row per book with an Open Library id, a one-line reason, a URL as evidence and a status (lead, have, reading, read, distilled, skip). `lit new` runs the beat's Open Library searches for books not yet listed; `lit due` says which tiers need research. Give it a book you own and `lit ingest` outlines it through readwright into `DATA/books/<book>/learnings.md`: principles in fresh words cited by chapter, then changes aimed at the beat's files or at a skill the beat feeds. `lit lint` checks citations, quote length and targets, and `lit distill` turns it into a `book` note that recall and everscout-ask find. The procedure is `kb/literature.md`. Book text never goes into the repository.

## Statistics

Each beat can keep a few numbers over time, so a growing data pool can be charted. The catalog is `metrics.md` in the beat folder: one row per metric with the research question it answers, a definition, unit, source, method, cadence, an Admiralty source grade (`B2`), a status and a version. Values go to `DATA/stats/series.csv`, one long-form CSV per beat (`date,metric,version,value,unit,source,note_ref`) that is only ever appended to.

- **Sources**: the beat's own tallies (`tally:notes`, `tally:<facet>/<entity>`, optionally as a share), GDELT news volume (`gdelt:` share, `gdelt-raw:` counts), Wikimedia pageviews (`wikipedia:en.wikipedia/<Article>`), a metric derived from two others, or a number entered by hand from a release. All keyless; Google Trends stays out because the only routes are scrapers.
- **Lifecycle**: new metrics are candidates. `stats review` proposes promotion after three values from a source graded C3 or better (you say yes, now or in advance with `stats approve`, after which it is promoted automatically once ready), and archiving when a metric is stale (collection failed for three periods, or no value for three periods) or flat (under 5% variation over eight values). You can archive one as irrelevant, gamed or superseded. Nothing is deleted. A definition change bumps the version, and charts split the series there. The thresholds can be changed under `stats` in `config.json`.
- **Charts**: `stats export` writes `DATA/stats/export.csv`. When [chartwright](https://github.com/m4bwav/chartwright) is installed (found next to this repository, in the Claude Code plugin cache, or at `$EVERSCOUT_CHARTWRIGHT`), it prints the commands for a line chart, terminal sparklines and small multiples, and `--charts` builds them into `DATA/reports/charts/`. Without chartwright the CSV opens in any spreadsheet.

The starter beats ship two or three candidate metrics each. `kb/stats.md` is what the skills follow; the research is `ai-docs/research/2026-09-27-beat-statistics.md`.

## Method

Everscout follows netnography (Kozinets 2020) for the stages and horizon scanning for the trend layer. A signal is one dated observation, and a trend needs three independent signals across two reports. Signals are scored on novelty, velocity, breadth, evidence and relevance. Reports use the ThoughtWorks radar rings: Adopt, Trial, Assess, Hold. Counting follows the LLM-wiki pattern: one note per thread, entities resolved through aliases in code, weight by comment count with time decay. URLs in reports have to come from notes or from pages logged as read; `lint` catches the rest. `kb/method.md` explains each step.

## Install

```
claude plugin marketplace add https://github.com/m4bwav/everscout
claude plugin install everscout@everscout --scope user
```

Google Antigravity: `agy plugin install https://github.com/m4bwav/everscout`.

Then run `python <plugin dir>/scripts/everscout.py where`, write `~/.everscout/config.json` with at least `contact`, and say "set up a scout for <subject>" or "scan the ai-video beat". Other agents (Copilot, Codex, Cursor) can use the six skill folders directly; AGENTS.md has the rules for working in the repository.

## Works with

- **[fetchwright](https://github.com/m4bwav/fetchwright)**: fetchwright is the page reader behind beat sources that block plain fetches. In return, fetchwright points Discord reads at everscout's invited-bot reader.
- **[readwright](https://github.com/m4bwav/readwright)**: beats read books with readwright: its outline goes in `toc.txt`, then the sections are read and distilled into learnings.
- **[chartwright](https://github.com/m4bwav/chartwright)**: when chartwright is installed, it builds the charts for the stats export (`--charts`).
- **[tokenwright](https://github.com/m4bwav/tokenwright)**: the token-saving beat distils books and papers into tokenwright's levers and habits.
- **[grindwright](https://github.com/m4bwav/grindwright)**: the multi-agent-grind beat feeds grindwright's crew rules (WIP limits, pull work, done means the checks ran).
- **Plugins that learn from beats**: beats feed the refreshes of [artwright](https://github.com/m4bwav/artwright), [ludowright](https://github.com/m4bwav/ludowright), [sfxwright](https://github.com/m4bwav/sfxwright), [musicwright](https://github.com/m4bwav/musicwright), [voicewright](https://github.com/m4bwav/voicewright) and [polywright](https://github.com/m4bwav/polywright).
- **[fractalwright](https://github.com/m4bwav/fractalwright)**: the fractal-art beat feeds fractalwright's refreshes with new tools, renderers and techniques.

The wiki's [Works with](https://github.com/m4bwav/everscout/wiki/Works-with) page describes each pairing in more detail.

## Tests

`python -m unittest discover -s tests` runs offline against synthetic fixtures and also checks every built-in beat. Skill evals live in each skill's `evals/evals.json` and run through the evergreen plugin's `evergreen-test`.

## Privacy

The CLI, the skills and the knowledge base run on your own machine. Your config, voice file and private beats stay in `~/.everscout/`, and notes, reports, statistics and the engagement ledger stay in the data folders your config names. Fetched pages are cached locally and the cache is purged after 48 hours. Nothing is uploaded to the author or to any everscout service, because there is none. The plugin has no hooks, no MCP server and no telemetry.

Scanning a beat is network traffic by design. The CLI sends plain HTTP GET requests, with no login or cookies, to the hosts on that beat's watch list. Only Discord needs a key, the token of your own bot. Those can be Reddit (www.reddit.com Atom feeds and search), the Arctic Shift Reddit archive (arctic-shift.photon-reddit.com, only when you set `reddit.reader` to `arcticshift` or `auto`), Hacker News through its Algolia API (hn.algolia.com), Bluesky (bsky.app and public.api.bsky.app), any Mastodon, Lemmy or Discourse server a beat names, YouTube channel feeds (www.youtube.com), GitHub release feeds (github.com) and awesome lists (raw.githubusercontent.com), Discord (discord.com, only with your bot's token), arXiv (export.arxiv.org and rss.arxiv.org), Hugging Face (huggingface.co), Google News search feeds (news.google.com), and any RSS or Atom feed URL a beat lists, such as a newsletter, blog or podcast. Statistics collection also queries GDELT (api.gdeltproject.org) and Wikimedia pageviews (wikimedia.org), and `lit new` asks Open Library (openlibrary.org) for books. Only when you set `reddit.thread_reader` to `fetchwright` (or pass `--thread-reader fetchwright`), everscout runs the separate fetchwright plugin, which sends each Reddit thread URL with your own Gemini API key to Google (generativelanguage.googleapis.com); on Gemini's free tier Google may use those prompts and answers to improve its products and human reviewers may read them. everscout itself never reads or stores the key. Each request carries its URL, which holds the beat's search terms. It also carries a User-Agent naming everscout, its version and the contact you set in `config.json`; Reddit requests also carry the Reddit user name you set there. Like any web visit, each host sees your IP address. Each beat's `sources.md` is its watch list, and `python scripts/everscout.py sources --beat <slug>` prints every feed URL the beat reads without fetching anything.

The skills also ask your agent to use its own web search and web fetch tools for beat research, the beat's web searches and pages the CLI has no reader for. Those requests go through your agent and fall under its privacy terms. Everscout never posts or sends messages: comment drafts are shown to you, and you paste them yourself.

The one credential everscout reads is DISCORD_BOT_TOKEN, if you set it for the Discord reader: from the environment or, on Windows, from your saved user environment. It is sent to discord.com only and never printed. The other environment variables it reads are EVERSCOUT_HOME, EVERSCOUT_DATA, EVERSCOUT_LOCAL, EVERSCOUT_BEATS, EVERSCOUT_READWRIGHT, EVERSCOUT_CHARTWRIGHT and FETCHWRIGHT_CLI, all of them local paths. When chartwright is installed, `stats export --charts` runs it on your machine to draw charts. Questions or problems go to the [issue tracker](https://github.com/m4bwav/everscout/issues).

## Prior art

last30days-skill (engagement-ranked briefs across many sources) is the closest cousin; everscout differs in keeping memory across runs, tallying a fixed vocabulary, and engaging under a conduct code. F5Bot and Syften showed that boolean keyword filters are enough for alerts. GummySearch showed what happens to a tool built on Reddit's paid API. `ai-docs/research/2026-09-26-prior-art.md` has the full survey.

## License

MIT.
