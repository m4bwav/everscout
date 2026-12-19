---
slug: procgen
title: Procedural generation for games and art: techniques and how they are judged
status: active
created: 2026-12-18
verified: 2026-12-18
engage: false
scan_cadence: weekly
report_cadence: monthly
half_life_days: 120
showcase_words: [i made, i built, generator, breakdown, how it works, devlog, source code, open source, released, tutorial, wave function collapse, wfc, noise, erosion, dungeon generator, l-system]
skip_words: [megathread, weekly thread, hiring, giveaway, promo code, for hire]
asked_words: [how do i, how would you, same seed, different output, too samey, repetitive, connected, solvable, performance]
mute_words: [promo code, affiliate, referral link, nft]
feeds: [procwright:procwright]
note_sections: [What it is, How it was made, Reception and interest, Why it matters, Questions this raises]
---

# Procedural generation for games and art: techniques and how they are judged

Follows people who build generators (terrain, dungeons, caves, WFC, plants, buildings, names, quests, loot) and the research on judging them. It feeds procwright. Shipped generators with a named method and a way of checking them matter more than pretty screenshots.

Split with neighbours: world maps, cities and tabletop maps go to mapwright's sources; fractal art to fractalwright; whether a game should use procgen at all is ludowright's.

## Scope

- In: technique write-ups and devlogs; open-source generators; noise, erosion, WFC and constraint solvers, grammars, L-systems, Markov text; determinism and seed bugs; expressive range, diversity and solvability checks; PCG workshop and FDG papers; PROCJAM entries; LLM-assisted generation with a check.
- Out: AI image generation with no generator; NFT and "infinite content" pitches; map art with no method.

## What we want to learn

1. Which techniques do shipped games use for each artefact, and why that one?
2. How do makers keep output varied and on-style, and how do they measure it?
3. Which seed and determinism bugs bite people (platform floats, hash salting, chunk order)?
4. Which checks (connectivity, key-and-lock, playtests by agents) do people actually run?
5. What new papers move the state of the art in a way a small team can use?

## Keep and skip

- Keep: a generator with its method named; before-and-after or seed sheets; a bug and its fix; a paper with code; a post-mortem on what players noticed.
- Skip: "what's the best noise library" with no answers worth reading; screenshots with no method.

## Engagement notes

Read-only at the start: `engage: false`. The scout drafts and a person sends; nothing is posted without the user's yes.
