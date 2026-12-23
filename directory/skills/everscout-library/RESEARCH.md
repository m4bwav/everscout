# Research: everscout-library

Findings that back [SKILL.md](SKILL.md). Changes they caused are in [CHANGELOG.md](CHANGELOG.md); lessons in [LEARNINGS.md](LEARNINGS.md); tests in [TESTS.md](TESTS.md); schedule in `evergreen.json`.

Topic: keeping up with a subject's books and distilling a provided book. Tier `medium`. Created 2026-10-30. Last refresh 2026-12-21.

## Current understanding

- R-20261030-1 **Open Library is the keyless book source.** `search.json` with `sort=new` and `fields` answers JSON with work keys, first publish year, ISBNs and subjects. The guidelines ask for a User-Agent with app name and contact (3 requests a second when identified, 1 otherwise), caching, and no bulk harvesting. https://openlibrary.org/developers/api (read 2026-10-30)
- R-20261030-2 **Google Books keyless is unusable.** On 2026-10-30 the keyless volumes endpoint answered 429 `RESOURCE_EXHAUSTED` on the shared anonymous daily quota. A key would be the user's to set up; not built.
- R-20261030-3 **Importance needs mixed evidence.** The first research pass for eight beats (ai-docs/research/2026-10-30-beat-literature.md) found practitioner listicles easy to get and syllabi or award lists harder; rows resting on one listicle are marked as judgment. Hence the two-kinds rule in kb/literature.md.
- The book-to-plugin distillation shape (principles cited by chapter, gaps naming a target file, proposals) follows the owner's 2026-10-22 book-learnings run, which worked across 19 tracks.

## Open questions

- Would a ready-made book-to-skill tool save work over `lit ingest` plus readwright, with claims still cited by chapter?

## Search plan

- Subject: `Open Library API changes <year>`; https://openlibrary.org/developers/api.
- Tooling: `book to skill agent <month year>`; github.com/virgiliojr94/book-to-skill.
- Practice: `LLM distill book knowledge base citations <year>`.
- Testing: `citation faithfulness book summary evaluation <year>`.

## Findings log

### R-20261221-1 · 2026-12-21 · Book sources unchanged; a popular book-to-skill tool exists
- Summary: Open Library's search answers without a key and its policy still reads 1 request a second, 3 when identified. Google Books without a key still answers 429. Tooling: virgiliojr94/book-to-skill (MIT, 40,682 stars, pushed 2026-12-20) turns a book into a core file plus one file per chapter, loaded on demand; its token savings are its own claim, and no per-claim chapter citation was found, which this skill requires. Noted, not adopted. Practice: Knowledge-as-Skill (arXiv 2609.25991) argues for traceable links from skill to source, as done here. Testing: nothing new.
- Track: subject, tooling, practice
- Sources: https://openlibrary.org/developers/api, https://github.com/virgiliojr94/book-to-skill, https://arxiv.org/pdf/2609.25991, live requests
- Magnitude: 0.15
- Applied: none
