<!-- Copy of kb/platforms.md, written by scripts/sync-skill-refs.py. Edit kb/platforms.md and run the script. -->
# Platforms: what everscout can read, and how

What each platform lets a personal scout read without paying, and how to name it in a beat's `sources.md`. Checked 2026-09-26 by live calls; the evidence and the terms clauses are in `ai-docs/research/2026-09-26-platform-access.md`. Platforms change their access every few months: when a source fails `everscout.py probe`, re-check here first, then refresh this file (the everscout-beat skill's research plan covers it).

## Source kinds the CLI fetches

| kind | `source` column | what the CLI calls | pace (per host) | thread reader | notes |
|---|---|---|---|---|---|
| reddit | `r/name` | `/r/<name>/new/.rss` (and `/top/.rss?t=week` with `--listing new,top`) | 45 s plus `x-ratelimit-reset` | yes, `/comments/<id>/.rss` | the feeds end 2026-11-13 (Reddit, 2026-10-10); config `reddit.reader` is `rss` by default; `auto` switches to the Arctic Shift row below on that date, `arcticshift` at once (an opt-in: grey footing). JSON and old.reddit need login; the Data API needs approval (Responsible Builder Policy) and ends for unregistered apps 2027-01-12. |
| reddit via Arctic Shift | `r/name` (same rows) | `arctic-shift.photon-reddit.com/api/posts/search?subreddit=<name>&after=&before=`, newest first, 100 a page, paged back through the window | 2 s (the maintainer asks for "a couple requests per second" at most); waits for `X-RateLimit-Reset` only on a 429 | yes, `/api/posts/ids` and `/api/comments/tree` (long branches stay folded and are counted) | an independent archive of Reddit, not Reddit. Checked 2026-10-15: posts minutes old, scores settle after about 1.5 days, so the fetch window ends `reddit.settle_hours` (36) ago and runs `--max-age-days` back; items carry points and comment counts. No score sort and no cross-subreddit search (one subreddit per request). `fields` accepts only the documented names (`permalink` draws a 400). Grey legal footing and an unknown future after March 2027: `ai-docs/research/2026-10-11-reddit-after-the-api.md`. Set `reddit.reader` to `arcticshift` to use it before the feeds end, `rss` to keep the feeds. |
| hn | a search query | Algolia `search_by_date`, stories since the fetch window | 1 s | yes, Algolia `/items/<id>` | no write API; generated comments are banned |
| rss | a feed URL | the URL | 3 s default | no | Atom, RSS 2.0 and RSS 1.0; Substack `/feed`, Medium `/feed/@user` or `/feed/tag/<tag>`, Ghost `/rss/`, WordPress `/feed/`, podcasts, Eurostat updates, Bandcamp Daily, arXiv category RSS (`export.arxiv.org/rss/<cat>`), Product Hunt `/feed`, PieFed `/community/<name>/feed` |
| youtube | channel id `UC...` or playlist id `PL...` | `youtube.com/feeds/videos.xml` | 2 s | no | about 15 newest videos with descriptions; the Data API needs a key. The feed server has answered 404 for every channel at once, on and off, since December 2025 (seen again 2026-10-16 while the channel pages answered 200): when all YouTube rows fail in one fetch the endpoint is down, not the ids, and `fetch` says so; leave `sources.md` alone (`ai-docs/research/2026-10-16-youtube-feeds-and-gdelt-refusals.md`) |
| github | `owner/repo` | `/<owner>/<repo>/releases.atom` | 2 s | no | many model repositories publish no releases (Wan2.2, ComfyUI-LTXVideo and MiniMax-H3 had none on 2026-09-27); then use an `rss` row on `commits/<branch>.atom` or `tags.atom`. A docs repo can be watched by folder: `commits/<branch>/<path>.atom` lists only commits that touch that path (checked 2026-11-03 on Comfy-Org/docs `tutorials`, 20 entries) |
| awesome | `owner/repo` of an awesome list (a curated README of links) | `raw.githubusercontent.com/<owner>/<repo>/HEAD/README.md`, one item per list or table entry with its section as the community | 2 s | no | the README has no dates, so the scout keeps a snapshot per list (`<local_root>/awesome/`) and dates each entry when it first sees it; the first read is a baseline dated 1970, so only entries added later reach a scan. Checked 2026-12-03 on msb-msb/awesome-local-ai (about 200 entries). For a deep harvest of one list use harvestwright's `hw.py awesome` |
| news | a search query | Google News RSS search | 10 s | no | undocumented; personal alerts only; store the source link, never republish |
| arxiv | an arXiv API query (`all:"video diffusion"`, `cat:econ.GN AND abs:inflation`) | `export.arxiv.org/api/query`, newest first | 15 s (the terms say 3 s; on 2026-09-26 repeated calls 4 s apart drew HTTP 406 for several minutes) | no | for a whole category prefer an `rss` row with `https://rss.arxiv.org/rss/<cat>`; metadata is CC0; never re-serve PDFs |
| mastodon | `#tag@instance` or `@user@instance` | `/tags/<tag>.rss` or `/@user.rss` | 3 s | yes, `/api/v1/statuses/<id>` and `/context` | some instances turn off logged-out tag feeds (then the row fails `probe`: try another instance); status search needs a token |
| bluesky | `@handle` or a feed generator `at://<did>/app.bsky.feed.generator/<rkey>` | profile RSS, or `app.bsky.feed.getFeed` on `public.api.bsky.app` | 1 to 2 s | yes, `getPostThread` | `searchPosts` needs login since 2025; a topic feed generator is the keyless way to follow a subject; find one with the web search or bsky.app's feed directory |
| lemmy | `c/name@instance` | `/feeds/c/<name>.xml?sort=New` | 3 s | yes, `/api/v3/post` and `/api/v3/comment/list` | |
| discourse | a forum base URL, or a category URL `https://forum/c/<slug>/<id>` | `/latest.rss`, or the category `.rss` | 3 s | yes, `/t/<id>.json` (first 20 posts) | a forum may require login; the default anonymous limit is 200 a minute |
| huggingface | `models?pipeline_tag=<tag>`, `spaces`, or `daily_papers` | `huggingface.co/api/...`, trending first | 3 s | no | good for "which models are rising"; the item is the model, not a discussion |
| web | a site name | nothing | | no | a reminder row: read by hand with the agent's web fetch |

Every request sends `everscout/<version> (+https://github.com/m4bwav/everscout; <contact>)` (Arctic Shift included), and Reddit gets its required `<platform>:everscout:v<version> (by /u/<user>)`. Set `contact` and `reddit_user` in `config.json`. Never swap in a browser User-Agent: a source that only answers a browser string is left out (Bing News was left out for this reason).

## Books (beat literature, `lit new`)

| kind | source | endpoint | pace | key | notes |
|---|---|---|---|---|---|
| openlibrary | a `search.json` query in literature.md `## Searches` | `openlibrary.org/search.json?q=...&sort=new&fields=...` | 1 s | no | ✓ 2026-10-30. Guidelines ask for a User-Agent with contact (3 a second identified), caching, no bulk harvesting; results cached a day. Subject queries work for economics and hiring; thin for personal websites. Google Books keyless answered 429 (shared daily quota) on 2026-10-30: not used |

## Statistics sources (beat metrics, `stats collect`)

Checked 2026-09-27 by live calls; evidence in `ai-docs/research/2026-09-27-beat-statistics.md`.

| `source` | what the CLI calls | pace | notes |
|---|---|---|---|
| `gdelt:<query>`, `gdelt-raw:<query>` | `api.gdeltproject.org/api/v2/doc/doc?mode=TimelineVol` (share %) or `TimelineVolRaw` (counts), `format=json`, start and end dates | 10 s | keyless; searches the last three months only; query syntax: quoted phrases, `OR` inside parentheses. Limit: the only official statement is the refusal itself, HTTP 429 with a plain-text body "Please limit requests to one every 5 seconds or contact ... for larger queries. All high-traffic users should switch to our ngrams dataset" (no Retry-After). Reports (gdelt-mcp-server issue 44, 2026) saw 429s at 5.2 s and at 30 s spacing, and blocks lasting a minute to a whole session; shared or cloud IPs may be refused on the first call. Checked 2026-09-27: one probe after 10 quiet minutes still got 429, so after a burst the block outlasts the 5 s rule. everscout: 10 s between completed calls, no retry in a run, a refusal starts a cool-down (1 h, doubling per refusal in a row, at most 24 h, in `LOCAL/cooldown.json`) during which `stats collect` skips GDELT metrics without writing a row; a success clears it. Evidence: `ai-docs/solutions/2026-09-27-gdelt-rate-limit.md`. |
| `wikipedia:<project>/<Article>` | `wikimedia.org/api/rest_v1/metrics/pageviews/per-article/<project>/all-access/user/<Article>/daily/<start>/<end>` | 1 s | keyless and documented; an article that does not exist answers 404 (recorded as failed); the title is the URL form (`Trip_hop`) |

Google Trends stays out: pytrends is archived, the official API is a closed alpha, and the replacements scrape through proxies (research note section 1).

## Keyed sources (not built in; the agent may use them when the user has a key)

Bluesky post search (app password), OpenAlex (free key; the keyless allowance is $0.10 a day since 2026), Semantic Scholar (free key, 1 a second), FRED API (free key), YouTube Data API (free key; 100 searches a day), Last.fm (free key), Discogs (free token, 60 a minute), Podcast Index (free key and secret), GitHub REST (PAT, 5,000 an hour), Product Hunt GraphQL (token).

| route | what it reads | pace | notes |
|---|---|---|---|
| Reddit threads via Gemini URL context ([fetchwright](https://github.com/m4bwav/fetchwright), a separate plugin, the user's `GEMINI_API_KEY`) | one thread a request, a thread URL already found another way: its title, post and comments, as Google's index holds them. everscout 0.5.0 reads threads this way when config `reddit.thread_reader` is `fetchwright` or `thread --thread-reader fetchwright` is passed (opt-in; listings stay on the feeds or Arctic Shift) | 5 s at least (`generativelanguage.googleapis.com`); stop at the first 429 and cool down for Google's stated retry time, at least an hour | Checked 2026-10-16 through everscout: 9 of 10 threads read, every comment real, about three quarters of the archive's comments (`ai-docs/research/2026-10-15-fetchwright-thread-reader-live.md`). **The free tier allows `gemini-3.8-flash` 20 requests a day**; a 429 on one model's quota now moves fetchwright to the next model, so run `gemini-3.5-flash-lite` first (config `fetchwright.models`). Threads over about 100 comments break the answer uncapped, so everscout asks for at most 100 (`fetchwright.max_comments`). A thread only hours old may not be in Google's index yet: it reads as not read, so use `--thread-reader same`. Stage 1: six of six test threads read right on `gemini-3.5-flash-lite`; long threads come back in part (89 of 251 comments); a thread must already be in Google's index. **Never Google Search for discovery**: the Gemini API terms forbid handing grounded results to another model and using them to find pages to crawl, so thread URLs come from Arctic Shift listings, the agent's own web search or links in other sources. **Free tier: Google may use the prompts and answers to improve its products and human reviewers may read them**, so send public thread URLs only, never anything private. fetchwright drops placeholders and lone handles; a note still follows conduct rule 16. Reddit's side is untested: no clause found that forbids reading Google's copy this way, none that permits it. Evidence: `ai-docs/research/2026-10-15-gemini-url-context-reddit-test.md`. |

### Reddit thread discovery without a listing

Checked 2026-10-16 (plan `ai-docs/plans/2026-10-16-reddit-discovery-after-arctic-shift.md`). Once nothing lists a subreddit (the feeds end 2026-11-13; Arctic Shift's collection is expected to end in March 2027), thread URLs come from three places, none of them a new host or a key:

| route | where the URL comes from | cost | coverage |
|---|---|---|---|
| pickup | `fetch` reads Reddit thread links (any permalink form, `redd.it`, links inside HTML and Bluesky facets) out of every non-Reddit item it fetched, and keeps them 14 days in the beat's state with where each came from | no extra requests | low, but these are the threads that travelled; a listed Reddit item linked elsewhere shows `linked Nx elsewhere` |
| the agent's own web search | Claude Code's WebSearch (never Gemini's), recorded with `discover add <url> --via websearch` | one search a query | medium for named topics, poor for "everything new in r/x" |
| captures | the user saves a page into `DATA/captures/` | the user's time | whatever the user reads |

`discover list --beat <slug>` ranks what is ready by mentions across platforms, then vocabulary and showcase words on the linking text, and prints coverage while a listing still exists (how many of the Reddit threads noted in the last 14 days pickup also found). A thread under a day old is held 24 hours after its first link, because Google's index may not have it yet, so fetchwright cannot read it; a search result is ready at once. Reads through fetchwright stop at `fetchwright.max_reads_per_scan` (default 10) between two fetches, with exit 6; the rest are marked `wanted` (at most five) and asked of the user as captures. Never Gemini's Google Search for discovery (conduct rule 17). Unchanged: Reddit's `/r/<sub>/s/<token>` share links are redirect tokens that only Reddit resolves, so pickup skips them.

## Data APIs worth knowing (no key; the agent fetches them directly)

World Bank `api.worldbank.org/v2/...?format=json`, IMF SDMX 3.0 `api.imf.org/external/sdmx/3.0/...` and DataMapper `imf.org/external/datamapper/api/v1/...`, OECD SDMX `sdmx.oecd.org/public/rest/...` (60 data queries an hour), ECB `data-api.ecb.europa.eu/service/data/...`, BIS `stats.bis.org/api/v2/...`, Eurostat `ec.europa.eu/eurostat/api/dissemination/...`, MusicBrainz `/ws/2/...` (1 a second, contact in the User-Agent), ListenBrainz `/1/stats/sitewide/artists` and `/1/explore/fresh-releases`, Civitai `/api/v1/models`. These are data, not discussion: a report cites them, a scan pairs them with the commentary.

## Discord (your own bot, invited by each server)

Checked 2026-11-02. A free bot that a server's admin added can read that server's channels through the REST API; `scripts/es_discord.py` does it and scans read `discord` rows (source `guild_id/channel_id`). Needs the Message Content intent and `DISCORD_BOT_TOKEN`. Self-bots and user tokens are banned. Read a few days at a time into paraphrased notes; no archives, no author names, no training. Read-only: the bot never posts. Setup, the invite message and the rules: [discord.md](discord.md).

## Closed, or forbidden to scrape

X/Twitter (no free reads), Threads keyword search (needs Meta approval), Instagram and TikTok (business or academic only), Telegram (the `t.me/s/` preview answers, but the terms forbid scraping), Bandcamp (no API; the Acceptable Use Policy forbids scraping and AI ingestion; only `daily.bandcamp.com/feed` is fine), SoundCloud (API closed), Resident Advisor (no API). Everscout does not read these. A beat that needs one says so in `beat.md` and relies on the user's own reading plus the web search.

## When a source fails

`everscout.py probe --beat <slug>` prints one line per source. `BAD 404` means the community or feed is gone (remove the row or fix the name). `BAD 403` or "not a feed" means a login wall or a block page: stop, do not retry within the hour, record it in the row's notes, and look for the platform's current rule here and in the research note. `429` is handled by the fetcher (it waits and retries up to three times).
