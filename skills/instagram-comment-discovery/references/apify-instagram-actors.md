# Apify Instagram Actor Notes

Use this file to verify the live actor schemas before running Instagram comment
discovery.

These notes were grounded against live `apify` CLI checks on 2026-06-17.

## Primary Actors

### 1. Profile-Led Posts Plus Comments

Actor:

```text
apify/export-instagram-comments-posts
```

Purpose:

- scrape recent posts from one or more Instagram profiles
- collect comments for each scraped post
- keep the flow profile-led instead of query-led

Verify schema:

```bash
apify actors info apify/export-instagram-comments-posts --input
```

Key input fields observed live:

- `username`
- `resultsLimitPosts`
- `resultsLimitComments`

Profile-led default:

```json
{
  "username": ["example_profile"],
  "resultsLimitPosts": 5,
  "resultsLimitComments": 20
}
```

Observed live output shape:

- `commentText`
- `commentTimestamp`
- `commentatorUserName`
- `commentatorProfilePicUrl`
- `postInfo.id`
- `postInfo.caption`
- `postInfo.url`
- `postInfo.ownerUsername`
- `postInfo.ownerFullName`
- `postInfo.hashtags`
- `postInfo.inputUrl`

Notes from the live schema and output checks:

- A live run on 2026-06-17 against `natgeo` succeeded and confirmed the comment
  rows include full `postInfo` inline.
- This output shape is good for grouping comments back to the same post and
  seed profile.
- This is the best default actor when you already know which profiles matter.

Typical call flow:

```bash
apify call apify/export-instagram-comments-posts --input-file input.json --silent --json
apify datasets get-items <datasetId> > comments.json
python3 scripts/normalize_apify_comment_results.py --input comments.json
```

### 2. Direct Post Or Reel Comments

Actor:

```text
apify/instagram-comment-scraper
```

Purpose:

- scrape comments from known Instagram post or reel URLs
- use when the seed post is already known

Verify schema:

```bash
apify actors info apify/instagram-comment-scraper --input
```

Key input fields observed live:

- `directUrls`
- `resultsLimit`
- `includeNestedComments`

Direct-post default:

```json
{
  "directUrls": [
    "https://www.instagram.com/p/EXAMPLE/"
  ],
  "resultsLimit": 25,
  "includeNestedComments": false
}
```

Notes from the live schema checks:

- The actor is strongest when you already have exact post or reel URLs.
- For broad comment discovery, the profile-led actor is usually a better
  starting point.

### 3. Hashtag-Led Posts

Actor:

```text
apify/instagram-hashtag-scraper
```

Purpose:

- scrape public posts or reels for a hashtag
- return post-level visibility-leverage surfaces without forcing a comment pass

Verify schema:

```bash
apify actors info apify/instagram-hashtag-scraper --input
```

Key input fields observed live:

- `hashtags`
- `resultsType`
- `resultsLimit`

Observed live output shape:

- `caption`
- `hashtags`
- `url`
- `commentsCount`
- `likesCount`
- `ownerUsername`
- `ownerFullName`
- `timestamp`
- `inputUrl`

Typical call flow:

```bash
apify call apify/instagram-hashtag-scraper --input-file input.json --silent --json
apify datasets get-items <datasetId> > posts.json
python3 scripts/normalize_apify_search_results.py --input posts.json
```

## Search Strategy Implications

- Profile-led collection should be the default.
- Direct-post collection is best once a specific post or reel is known.
- Open keyword search is weaker here than on other platforms.
- On Instagram, profile choice matters more than query cleverness.
- Comments matter more than captions for `direct_buyer` work.
- Hashtag-led post discovery is a valid final surface for
  `visibility_leverage`.
