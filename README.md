# Instagram Signal Finder

Instagram Signal Finder is a Codex and Claude Code plugin for turning an offer
into real Instagram posts and comment threads worth engaging now for buyer
signal or audience visibility.

It is built for comment-first discovery. On Instagram, profile selection and
reel or post selection matter more than open keyword search. The public signal
is usually in the comments, not in the creator caption alone.

The optimization target is `goodput`, not raw visibility. A run only counts as
successful when it surfaces credible, target-adjacent engagement opportunities.
Visibility-only chatter does not count as success.

## What the plugin provides

- An `instagram-comment-discovery` skill under
  `skills/instagram-comment-discovery/`
- Comment-first seed and scoring guidance under `references/`
- An Instagram-specific engagement rubric and comment-mode guide
- Skill-local memory for domain notes, URL notes, ICP notes, strategy-specific
  seed-pack notes, run-ledger notes, and comment logs
- Seed-pack memory for curated winning and losing profile clusters per offer
  plus ICP
- A helper script to resolve and scaffold memory note paths
- A helper script to normalize Apify Instagram comment datasets into grouped
  post plus comment shapes
- Codex marketplace metadata at `.codex-plugin/plugin.json`
- Claude Code marketplace metadata at `.claude-plugin/plugin.json`

## Best for

- finding recommendation asks and pain in Instagram creator audiences
- separating creator relevance from commenter intent
- seeding brand-building around the right profiles and post clusters
- learning the audience language around a workflow problem
- finding public thread opportunities without relying on weak keyword search

## What it does

The plugin adds a research skill that:

- reads an offer URL or short offer summary
- turns the offer into comment-level signal patterns
- prefers profile-led and post-led comment collection over weak open search
- treats open search as seed discovery only
- uses Apify-backed Instagram comments scraping as the primary source of signal
- ranks comments by buying prediction, audience relevance, and engagement value
- drops creator self-comments by default
- keeps surfaced hits focused on direct questions and first-person pain
- suppresses thin threads with fewer than three external substantive comments
- filters praise spam, fandom chatter, and low-information reactions
- classifies kept comments into `direct_buyer`, `visibility_leverage`, or `discard`
- keeps only the `engage_now` set and discards the rest
- drafts thread-aware public reply angles when the comment is worth engaging

## Retrieval contract

- The returned queue is `raw surfaces -> engage_now -> discard`.
- There is no watch bucket or maybe-later bucket in the published contract.
- On Instagram, open search is seed discovery only. The real motion is
  profile-led or post-led retrieval plus comment scoring.

## Runtime requirements

This plugin ships a skill. It does not bundle its own MCP server or app
connector.

It works inside Codex by using the tools already available in the current run.

### Required

- Codex plugin support with skill loading enabled
- `python3` for the bundled helper scripts
- an authenticated local `apify` CLI session or an Apify tool surface in the
  current run

### What happens without them

- without Apify tooling, the plugin can still build the offer summary, seed
  strategy, ranking framework, and likely profile hypotheses
- without live Instagram scraping, it should say that live discovery is blocked
  instead of pretending the run happened

## How it works

1. Read skill-local memory notes for domain, URL, ICP, and comment-log tuning.
2. Reuse the curated `seed_packs/` note before inventing fresh search terms.
3. Break the offer into comment-level signal patterns such as recommendation
   asks, workflow confusion, and first-person need.
4. Build seed profile, seed post, and optional fallback search hypotheses.
5. Run `apify/export-instagram-comments-posts` for profile-led collection or
   `apify/instagram-comment-scraper` for direct post URLs.
6. Normalize the dataset into grouped posts plus comment rows with thread
   viability, self-comment exclusion, and default keep or suppress decisions.
7. Rank comments, penalize praise spam and low-information chatter, and split
   the kept set into commercial outcomes plus action types.
8. Use profile-led iteration instead of pretending weak keyword search will do
   the whole job.
9. Draft casual, thread-aware replies or follow-up angles when asked.

## Usage

Example prompts:

- Find Instagram signal for `https://audienti.com/exo` and show the best posts and comments.
- Turn this offer into Instagram seed profiles, findings, and reply angles.
- Find real Instagram comments where this ICP is asking for help with the problem.
- Run Instagram comment-first industry search and engagement for this offer and tell me what I should write.

## Repository layout

```text
.codex-plugin/plugin.json
.claude-plugin/plugin.json
skills/instagram-comment-discovery/SKILL.md
skills/instagram-comment-discovery/assets/finding-template.md
skills/instagram-comment-discovery/references/apify-instagram-actors.md
skills/instagram-comment-discovery/references/comment-modes.md
skills/instagram-comment-discovery/references/comment-signal-framework.md
skills/instagram-comment-discovery/references/instagram-engagement-rubric.md
skills/instagram-comment-discovery/scripts/normalize_apify_comment_results.py
skills/instagram-comment-discovery/scripts/resolve_memory.py
skills/instagram-comment-discovery/memory/README.md
skills/instagram-comment-discovery/memory/lessons.md
skills/instagram-comment-discovery/memory/domains/
skills/instagram-comment-discovery/memory/icps/
skills/instagram-comment-discovery/memory/run_ledgers/
skills/instagram-comment-discovery/memory/seed_packs/
skills/instagram-comment-discovery/memory/urls/
skills/instagram-comment-discovery/memory/comments/
skills/instagram-comment-discovery/memory/templates/
```

## Validation

```bash
python3 /Users/williamflanagan/.codex/skills/.system/plugin-creator/scripts/validate_plugin.py .
python3 /Users/williamflanagan/.codex/skills/.system/skill-creator/scripts/quick_validate.py skills/instagram-comment-discovery
skills/instagram-comment-discovery/scripts/resolve_memory.py --url https://example.com --icp "AI startup founders" --strategy "visibility_leverage"
python3 skills/instagram-comment-discovery/scripts/normalize_apify_comment_results.py --input sample.json
```

The memory resolver command is a read-only smoke test when run without
`--scaffold`.

## Marketplace source

Marketplace entries can reference this repository:

```text
https://github.com/audienti/instagram-comment-finder.git
```

## License

Copyright (c) 2026 OMALab, Inc. All rights reserved.

This plugin is not open source. Wholesale copying, redistribution, resale, or
publication of substantial portions requires prior written permission. Fair
use, short quotations, references, summaries, links, and commentary are not
limited. Attribution to OMALab, Inc. and a link to this repository are
requested when quoting or referencing the work.
