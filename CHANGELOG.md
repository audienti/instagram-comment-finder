# Changelog

## 0.1.4 - 2026-06-20

- Hardened the post-level visibility gate to discard engagement-bait and hard
  self-promotional Instagram posts such as keyword-comment bait.
- Added a self-check that proves a real visibility surface stays in while bait
  gets dropped.

## 0.1.3 - 2026-06-20

- Added a post-level Instagram hashtag or profile normalizer so
  `visibility_leverage` runs can keep strong posts without forcing a comments
  pass first.
- Updated the skill, README, and actor notes to treat hashtag-led Instagram
  posts as valid final surfaces for audience-leverage work.

## 0.1.2 - 2026-06-20

- Fixed the `engage_now` gate so threads below the minimum external
  substantive-comment threshold no longer slip through as false positives.
- Added a tiny threshold-gate self-check for the Instagram normalizer.

## 0.1.1 - 2026-06-20

- Renamed the user-facing plugin surface to Instagram Signal Finder.
- Tightened the published contract to `raw surfaces -> engage_now -> discard`.
- Kept Instagram specific retrieval honest: profile-led and post-led first,
  open search only for seed discovery.

## 0.1.0 - 2026-06-16

Initial release.

- Added a standalone `instagram-comment-discovery` skill under
  `skills/instagram-comment-discovery/`.
- Set the v1 retrieval path to Apify-backed Instagram comment discovery using
  profile-led and post-led collection.
- Added a normalizer script so Instagram comment datasets can be grouped into
  posts plus comments before scoring.
- Added Instagram-specific filtering rules for creator self-comments, praise
  spam, fandom chatter, and low-information reactions.
- Added skill-local memory scaffolding for global lessons plus domain-, URL-,
  and ICP-specific tuning.
