---
name: instagram-comment-discovery
description: Use when the user asks to find Instagram signal, audience questions, creator-thread signal, or public reply opportunities for an offer, product, or ICP.
---

# Instagram Signal Discovery

Convert an offer into ranked Instagram comment threads that reveal real
audience intent, pain, and engagement opportunities.

The objective is `goodput`: credible, target-adjacent engagement opportunities
per run. Do not optimize for raw visibility, broad chatter, or creator reach
alone.

## Use This Skill To Produce

- A compact summary of the offer, ICP, and likely audience language
- A seed strategy across profiles, posts, and fallback search ideas
- Reusable seed-pack memory so winning and losing profile clusters persist for
  each offer plus ICP
- One or more bounded Apify runs using Instagram comments collection
- Ranked comments with signal strength, fit, audience context, and a reply
  angle
- A track split across base direct-demand retrieval and additive
  visibility-leverage retrieval
- An outcome split across `direct_buyer`, `visibility_leverage`, or `discard`
- A surface split across `buyer_authored`, `competitor_audience`,
  `creator_audience`, `community_audience`, or `partner_audience`

## Inputs

- Prefer an offer URL. If absent, use a short offer description.
- Optional: ICP, seed profiles, seed posts, excluded creator types, time
  window, spend cap, or whether to include replies where supported.

## Brand-Building Frame

- Treat this skill as a recurring brand-building and audience-learning system,
  not a one-shot buyer export.
- Visibility-only threads only count when they are credible visibility-leverage engagement opportunities, not passive chatter.
- Dedupe exact comments and repeated rows, not profiles forever.
- Repeated appearances from the same profile cluster can be good if the
  audience keeps exposing fresh intent.
- Classify kept hits into repeat status:
- `net_new`
- `known_good_repeat`
- `new_voice_in_known_cluster`
- `already_engaged_surface`
- Penalize repetition only when it is the same praise spam, fandom chatter, or
  low-substance noise.

## Rules

- Before building queries, inspect skill-local memory under `memory/domains/`,
  `memory/urls/`, `memory/icps/`, `memory/seed_packs/`, and
  `memory/comments/` when an ICP is present.
- Review `memory/lessons.md` first for global rules learned across prior runs.
- Treat `memory/domains/` as reusable domain tuning and `memory/urls/` as
  offer- or page-specific tuning.
- Treat `memory/icps/` as the highest-signal note for an exact `offer + buyer
  lens` pairing.
- Treat `memory/seed_packs/` as the source of truth for curated winning seeds,
  losing seeds, and search-refresh rules for an exact offer plus ICP pairing.
- Treat `memory/comments/` as the public engagement log so the skill does not
  repeat the same angle in the same cluster.
- Separate `strategy` from `surface_family`.
- Strategy answers `why this is worth engaging commercially`.
- Surface family answers `whose authored surface or audience produced the
  signal`.
- Use `buyer_authored` for direct operator or buyer surfaces and the other
  surface families for competitor, creator, community, or partner audiences.
- Reuse stable tuning from memory unless fresh live results contradict it.
- Treat this as industry search and engagement. `direct_buyer` is one lane,
  not the whole system.
- Never let competitor, influencer, partner, or adjacent-offer surface
  tracking replace direct pain, topic, symptom, or recommendation retrieval.
- A full run should usually keep one base direct-demand track such as
  `direct_buyer + buyer_authored`, then add one or more visibility-leverage
  tracks such as `visibility_leverage + creator_audience` or
  `visibility_leverage + competitor_audience`.
- The top-level question is not `is this a relevant profile`. The top-level
  question is `is this comment predictive that this person or audience would
  care about what we sell`.
- On Instagram, profile selection matters more than open keyword search.
- Default to profile-led or direct-post comments for `direct_buyer`.
- Let a strong hashtag or post surface qualify on its own for
  `visibility_leverage` when the root post is good enough to engage.
- When the strategy is `visibility_leverage`, prefer
  seeded named competitors, creators, consultants, educators, communities, or
  partners before refreshing through open search.
- Treat open search or hashtag discovery as seed discovery for `direct_buyer`
  lanes. For `visibility_leverage`, a strong root post can be a final surface
  even before comment deepening.
- Search for first-person pain, recommendation asks, tool questions, workflow
  confusion, and aspiration gaps, not just category keywords.
- Separate `creator fit` from `commenter fit`. The creator can be low direct
  buyer fit while the commenters are highly useful.
- First-person self-report and direct questions are usually the strongest
  comment-level signals.
- Drop creator self-comments by default.
- Keep hits by default only when they are direct questions or first-person pain
  signals after low-signal and self-promo filters.
- Instagram comments are often shorter and lower-density than LinkedIn or
  Reddit. Require stronger evidence before treating a short comment as buying
  intent.
- Generic praise, emoji-only reactions, and fandom chatter should not outrank
  substantive comments.
- Suppress threads with fewer than three external substantive comments or zero
  actionable comments after filtering.
- Always report the real seed shape used: profile-led, post-led, or
  fallback-search-led.
- If an ICP is provided, use it as a scoring prior, not a hard gate.
- Report whether each kept hit is `net new`, `repeat from known-good cluster`,
  or `already engaged in this cluster`.
- Classify each kept comment by `speaker perspective`, `comment type`, and
  `commercial class`.
- Public replies in large creator threads can look thirsty or spammy. Use them
  only when the comment clearly invites a useful answer.
- The returned queue is `raw surfaces -> engage_now -> discard`.
- There is no watch bucket, `deepen_now`, or maybe-later bucket in the
  published contract. If it is not worth engaging now, discard it.
- When asked for a reply, write a comment-specific reply that references the
  actual comment and gives real help. Do not generate generic example replies.
- Do not reuse the same reply angle against the same author, post, or profile
  cluster when the comment log shows it was already used recently.
- Before drafting a reply, classify the thread using
  `references/comment-modes.md`.
- Replies should sound like a practitioner, not a marketer: casual, concrete,
  and useful.
- Prefer 1-3 short paragraphs over one dense block.
- Avoid em dashes, semicolons, and colon-heavy phrasing in drafted replies.
- Prefer plainspoken wording over compressed, high-density phrasing.
- Verify the live Actor schema before running the scraper.
- Prefer the Apify tool surface when it is available in the current run.
- Otherwise use an authenticated `apify` CLI session.
- Use the result template in `assets/finding-template.md`.

## Workflow

1. Inspect memory.
   - Read `memory/lessons.md` first.
   - Resolve the base direct-demand track first.
   - Then resolve additive surface tracks one by one so buyer-authored pain
     priors and audience-surface priors stay separate.
   - If a URL is available, run
     `python3 scripts/resolve_memory.py --url "<offer_url>" --icp "<icp>" --strategy "<strategy>" --surface-family "<surface_family>" --scaffold`
     when an ICP is present, otherwise omit `--icp`.
   - Use the script output to find the matching domain note, URL note, ICP
     note, seed-pack note, and comment note.
   - Treat these notes as priors, not truth. Live results can override them.
   - Reuse the curated seed-pack before inventing new open-search ideas.

2. Read the offer.
   - Open the URL or inspect the provided summary.
   - Extract: ICP, promised outcome, broken alternatives, costly symptoms,
     urgency triggers, named tools, and adjacent creator or educator
     ecosystems.

3. Translate the offer into comment-level signal primitives.
   - Build 3-6 concrete situations that would make a commenter ask for help,
     expose pain, or request recommendations.
   - Build the phrases people would write when they are stuck, shopping, or
     comparing.
   - Build adjacent question patterns, tool-ask patterns, and workflow-friction
     patterns.
   - If an ICP is given, extract the strongest observable proxies: job words,
     business clues, self-description clues, and urgency triggers.
   - Use `references/comment-signal-framework.md`.

4. Build the seed strategy.
   - Start from `memory/seed_packs/` when a matching offer plus ICP pack
     exists.
   - Build the retrieval stack in this order:
   - base direct-demand track: comment-level pain, topic, recommendation, and
     workflow-friction retrieval from likely buyer-authored or buyer-adjacent
     surfaces
   - additive visibility-leverage tracks: competitors, influencers, consultants,
     communities, partners, or adjacent offers speaking to the same audience
   - Do not drop the base direct-demand track just because a surface track
     exists.
   - Build a surface map before refreshing seeds:
   - `buyer_authored`: buyers or operators showing their own situation
   - `competitor_audience`: competitor accounts with overlapping buyer
     audiences
   - `creator_audience`: educators, creators, consultants, or advisors
   - `community_audience`: niche communities, media, or theme pages
   - `partner_audience`: implementation, tooling, or service partners
   - If the motion is `visibility_leverage`, start from
     named surface seeds first and only then widen into fallback search.
   - Prefer profile-led seeds first:
   - creators who teach the workflow
   - operators showing lived examples
   - niche vendors whose audiences ask practical questions
   - adjacent communities or category educators
   - Use post-led seeds when the user already has specific Instagram post or
     reel URLs.
   - Use open search only when strong seed profiles are missing and be honest
     that it is weaker than profile-led collection.
   - Use hashtag-led post discovery when the motion is explicit
     `visibility_leverage`.

5. Choose the collection shape.
   - Profile-led defaults:
   - actor: `apify/export-instagram-comments-posts`
   - `username=[...]`
   - `resultsLimitPosts=3` to `10`
   - `resultsLimitComments=10` to `50`
   - Post-led defaults:
   - actor: `apify/instagram-comment-scraper`
   - `directUrls=[...]`
   - `resultsLimit=10` to `50`
   - `includeNestedComments=true` only when replies are worth the extra noise
   - Hashtag-led visibility defaults:
   - actor: `apify/instagram-hashtag-scraper`
   - `hashtags=[...]`
   - `resultsType="posts"`
   - `resultsLimit=5` to `20`
   - normalize with
     `python3 scripts/normalize_apify_search_results.py --input <dataset.json>`
   - Open-search fallback:
   - use only to discover likely seed profiles or posts

6. Run the Actor.
   - Fetch schema and confirm any field changes against
     `references/apify-instagram-actors.md`.
   - If the Apify tool surface is available:
   - use the equivalent actor-details, actor-run, and dataset-items flow
   - keep the first pass bounded with a small spend cap when supported
   - If the Apify tool surface is not available but the `apify` CLI is
     authenticated:
   - run
     `apify actors info apify/export-instagram-comments-posts --input`
     to confirm the profile-led schema
   - save the actor input JSON to a local file
   - For comment-led runs, call the comments actor and normalize with
     `python3 scripts/normalize_apify_comment_results.py --input <dataset.json> --min-external-substantive-comments 3`
   - For hashtag-led or post-led visibility runs, call the hashtag or posts
     actor and normalize with
     `python3 scripts/normalize_apify_search_results.py --input <dataset.json>`
   - save dataset items to a local JSON file
   - run
     `python3 scripts/normalize_apify_comment_results.py --input <dataset.json> --min-external-substantive-comments 3`
   - For direct post URLs, verify
     `apify/instagram-comment-scraper` and use it when the post is already
     known.
   - If neither path exists, say that live Instagram scraping is blocked and
     stop instead of pretending the run happened.

7. Rank and filter.
   - Start with hard exclusions:
   - creator self-comments
   - generic praise with no problem signal
   - emoji-only or one-word reactions
   - fandom chatter unrelated to the offer
   - inside jokes or purely social comments
   - creator self-replies unless they add useful context
   - self-promotional comments
   - threads with fewer than three external substantive comments
   - Then classify each surviving comment on:
   - `comment type`
   - `speaker perspective`
   - `commercial class`
   - `repeat status`
   - Then score each surviving comment on:
   - offer relevance
   - comment-level ICP fit
   - commenter-level buyer likelihood
   - first-person specificity
   - recommendation or evaluation intent
   - workflow pain
   - urgency
   - creator-audience relevance
   - engagement opportunity
   - buying prediction
   - visibility value
   - Use explicit evidence only: the comment text, creator context, commenter
     handle or profile clues, tool mentions, and question structure.
   - Up-rank:
   - direct questions
   - first-person self-report
   - recommendation asks
   - comments that reveal a failed workflow or missing capability
   - comments whose wording sounds like a real buying or implementation problem
   - Down-rank:
   - praise
   - social-only chatter
   - generic inspiration comments
   - fandom behavior
   - comment patterns that are obviously copied or spammy

8. Present the findings.
   - Use the structure in `assets/finding-template.md`.
   - State whether the run was profile-led, post-led, or fallback-search-led.
   - Show the seed profiles or seed posts used.
   - Show whether those seeds came from a curated seed pack or from a fresh
     fallback search pass.
   - Report the outcome split clearly so direct-buyer and visibility-leverage do
     not get blended together.
   - Report the track split clearly so direct pain/topic opportunities stay
     separate from competitor, influencer, and audience-surface opportunities.
   - Report the surface split clearly so buyer-authored, competitor, creator,
     community, and partner motions do not get blended together.
   - Call out how many threads were suppressed for being thin, noisy, or
     self-comment heavy.
   - Include the creator context, commenter context, comment text, why it is
     predictive, the surface family, the repeat status, the action type,
     and a suggested reply or follow-up angle.
   - If the user asks for a reply, provide a concrete draft for the
     highest-priority comments.
   - Note the `comment mode` used for each drafted reply when it affects tone
     or structure.

9. Update memory.
   - Update `memory/lessons.md` when a lesson should apply across domains and
     future offers.
   - Update the domain note when the learning is reusable across the company or
     category.
   - Update the URL note when the learning depends on a specific page, wedge,
     ICP, or offer framing.
   - Update the ICP note when the learning depends on a specific buyer lens.
   - Update the seed-pack note when a profile, search family, or surface
     family should be kept, avoided, or only used for refresh discovery.
   - Update the comment note when a reply is drafted, posted, edited, ignored,
     or gets a meaningful response.
   - Record what worked, what drifted, which profiles or profile clusters were
     productive, and which comment patterns were useful versus repetitive
     noise.

10. Iterate only after reviewing pass 1.
    - Expand from known-good profiles and profile clusters before inventing a
      fully new query set.
    - Use open search only when you need to refresh the seed map.
    - Deepen replies only after the comment-level pattern is proven.

## Deliverable Format

- `Offer summary`: ICP, outcome, predictive conditions, triggers
- `Seed strategy`: profile-led, post-led, or fallback-search plan
- `Seed pack`: resolved seed-pack path plus curated keeps, avoids, and refresh
  rules
- `Run config`: the actor input actually used
- `Track split`: counts for `direct_demand` and `visibility_leverage`
- `Outcome split`: counts for `direct_buyer`, `visibility_leverage`, and `discard`
- `Surface split`: counts for `buyer_authored`, `competitor_audience`,
  `creator_audience`, `community_audience`, and `partner_audience`
- `Goodput`: counts and rates for goodput comments, goodput threads, and
  visibility-only comments that did not become credible engagement
  opportunities
- `Findings`: ranked list from `assets/finding-template.md`, including
  `comment type`, `speaker perspective`, `commercial class`, `surface family`,
  `repeat status`, `action type`, `comment fit`, `commenter fit`, `buyer confidence`, and any
  exclusion or noise flags
- `Suppressed threads`: threads dropped for low volume, self-comment dominance,
  or lack of direct-question or first-person pain signal
- `Action`: for each kept hit, include `action type` and, when
  requested, a concrete draft reply or follow-up angle
- `Comment tracking`: the resolved comment note path and any entries that
  should be added or updated
- `Memory updates`: note files created or updated, and the main tuning captured
- `Next moves`: best profiles to reuse as seeds, best fallback seed
  expansions, or follow-up on threads where we already posted
