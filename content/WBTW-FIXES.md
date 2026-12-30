# What Broke This Week: fixes block on /new/

`daily_log.py` reads `content/wbtw-fixes.json` and, after `build.py` writes the site, inserts a
"What Broke This Week: fixes" block right after the page lede:

- English `/new/`: above the Daily builder log.
- pt-BR `/pt/new/` and es `/es/new/`: after the lede (these pages have no daily log).
- The 8 noindex locales are not changed.

Each episode entry becomes one line with its own stable anchor, for example
`https://tools.lalipublications.com/new/#fix-ep6` (same anchor on `/pt/new/` and `/es/new/`).
The block is generated from the data file on every build, so rebuilds keep it. Never edit the HTML by hand.

## Add a new episode (for example Ep7, once it is live on YouTube)

1. Append one entry to `episodes` in `content/wbtw-fixes.json`, at the end (append new entries; all three language pages display entries newest first by publication date, with later-added entries first when dates match):

```json
  {
   "id": "fix-ep7",
   "label": {"en": "Ep7", "pt": "Ep. 7", "es": "Ep. 7"},
   "published": "YYYY-MM-DD",
   "tool": "Tool name as the vendor writes it",
   "title": "Published YouTube title",
   "video_url": "https://youtu.be/VIDEO_ID",
   "break_kind": "error",
   "break": {"en": "\"Exact error string\" (pt/es optional; omit to keep the English string)"},
   "fix": {"en": "One-line fix.", "pt": "...", "es": "..."},
   "sources": [
    {"name": {"en": "Source name", "pt": "...", "es": "..."}, "url": "https://official-source"}
   ]
  }
```

   - `id`: `fix-ep7` (lowercase, hyphens only). Don't reuse or rename an existing id; links point to it.
   - `published`: the YouTube publish date in Pacific Time.
   - `break_kind`: `"error"` when `break` is an exact error string, `"problem"` for a described symptom.
   - Use only facts from the published YouTube description or the site, checked at the official source.
2. Build: `python3 build.py`. A validation error names the entry and field.
3. Check: `python3 /workspace/check_site.py site` shows `broken 0`; `grep -ri surroach site/` prints nothing.
4. Commit and deploy with `/workspace/deploy_ghpages_master.sh "..."`, after checking nobody else is mid-deploy.

The build fails if the file contains the user's surname, "Stripe" or a `utm_` tracking parameter.

## Entries without a video

A sourced entry with no published video uses the same fields and sets `"video_url": ""`; no episode link is rendered.
Short news uses an id starting with `news-` and `"break_kind": "news"`. In both cases, `published` is the Pacific Time date the entry is published on /new/.
