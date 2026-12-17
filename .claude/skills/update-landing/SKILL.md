---
name: update-landing
description: Scan the sibling projects in the parent folder and refresh this landing page - what each project is, what changed recently, and what's next - then commit and push. Use when asked to update or refresh the landing page, catch it up with recent work, or scan the peer projects.
---

# Update the landing page

`index.html` is hand-written, public, and deployed by GitHub Pages on every push to `main`. Most of the sibling projects are private. Treat every word you add as published.

## 1. Scan

Check `git status` here first. If there are edits you didn't make, keep them out of your commit and say so.

```
python .claude/skills/update-landing/scan.py
```

It prints each sibling's git state, recent commits and `LATEST.md` sections, and marks it:
- `CHANGED`: newer activity than its row on the page
- `NEW`: active in the last 120 days with no row
- `same` / `no row`: leave alone (`--all` prints them in full)

`LATEST.md` is the main source; use commits when it is missing or older. Read only, and never edit, commit or push a sibling project. If a `LATEST.md` is out of date, mention it in the report.

## 2. Update the activity grid

Edit only the `CHANGED` and `NEW` rows, plus the `landing` row, inside `<section class="latest">`. Newest first; the date is the project's last real activity.

```html
<div class="latest-row">
  <span class="latest-name">folder-name</span>
  <span class="latest-date">YYYY-MM-DD</span>
  <div class="latest-desc">
    <p class="latest-what">What the project is and does today, in one sentence.</p>
    <p>What changed recently, in one to three sentences.</p>
    <p><span class="latest-label">Next</span> The next one or two steps.</p>
  </div>
</div>
```

- Write for someone who has never seen the project: what it does for a person, not function names, file names or test counts. Under 85 words a row.
- State limits honestly ("runs in the emulator, not yet on a real phone").
- Leave out the Next line when the source gives no next step. Don't invent one, and don't publish anything marked as a guess or inferred.

**Never publish:** money amounts, balances, holdings, account or broker details; health readings; names of people other than those already on the page; emails, keys, internal URLs, or security gaps that are still open; unpublished research results; interview answers; licence or legal worries. For fingod, describe features only, never what the portfolio contains.

## 3. Update the cards

For each changed project, check its card: description, links, run command and port, and `data-fallback-date`. Open any live URL you add or keep (`curl -s -o /dev/null -w "%{http_code}"`) and remove buttons that are dead.

Add a card only once a project has a git repo with a commit and is worth showing; until then a row is enough. A new card needs an `icons/<name>.svg`, a `card--<name>` style, and the project count in the hero and in `LATEST.md`. Set `data-repo` and a Repo button only for public repos; for private ones `data-fallback-date` alone decides the sort order, so keep it current.

## 4. Check

```
python .claude/skills/update-landing/scan.py --check
```

Fix every `PROBLEM`. The check only catches obvious patterns, so also reread the diff against the never-publish list. Then look at the page in a browser, in both themes and at phone width.

## 5. Record and publish

1. Add a dated entry at the top of "Recently tried" in `LATEST.md`: what was updated, what was left out and why. Keep at most 5 entries. This file is public too.
2. Stage files by name, commit, `git fetch`, and push `main` normally. Never force-push. If the push is rejected, stop and report.
3. Confirm the Pages build finished (`gh run list --limit 1`) and the live page shows the new text: https://lampofsocrates.github.io/landing/

Report: which rows and cards changed, what was left out, and any sibling with unpushed or uncommitted work.
