## What this is
The portfolio landing page for `~/code/2026` — a static HTML/CSS/JS site listing pet projects as cards, with live GitHub commit badges and a "Latest activity" summary grid.

## Where it runs
Static site, no build step. `app/` also holds "Landing Claude App", a tkinter
desktop launcher (`pythonw app/launcher.py`; `python app/install.py` puts the
shortcut on the Desktop). Deployed by GitHub Pages from `main` (root) at https://lampofsocrates.github.io/landing/ — a push is the deploy; commit badges fetch live from the GitHub API client-side (cached 30 min in localStorage).

## Features
- Project card grid (24 cards) with sort (Recent/Name) and view (Cards/List) toggles
- Live "Updated X ago · N commits" badges per card via GitHub API, with localStorage caching and stale-while-revalidate fallback
- Dark/light theme toggle, persisted
- Hand-authored "Latest activity" summary grid at the top, refreshed periodically from each project's own status
- `app/` desktop launcher: one section per project (vsal media browser/data table, fingod, landing, vsal cli) with a timestamped log panel underneath recording every button press and its outcome

## Recently tried
- 2026-12-03: Caught up with siblings. agentlab: activity row to 12-03, card gains a Mirror button (lampofsocrates.github.io/agent-lab) and loses its Repo button, which pointed at the private repo; fallback date 12-03. hock: row and card now cover `stride/` (human running coach), worded without the demo/licence detail. awesome_interviews: activity row only, no card (not a git repo yet). Left out on purpose: EEEM030-sound (coursework, private) and sound (a lecture recording, not a project). Still 24 cards. Committed and pushed.
- 2026-10-04: agentlab activity row and card refreshed from its LATEST.md (collapsible panes, animated walkthroughs + quizzes, typing console with trace tab, uptime "probe internal" attack + G8 argument policy, see-the-code per agent, load-test latency fix); fallback date 10-04. Committed and pushed.
- 2026-09-29: Added agentlab card (`.card--agentlab`, `icons/agentlab.svg`, no `data-repo` because private; Live button to agentic-ai-lab.pages.dev), activity row, count 23 -> 24. Committed and pushed.
- 2026-09-20: itinmap got its first commit and a private GitHub repo, then a card here (`.card--itinmap`, `icons/itinmap.svg`, no `data-repo` because private); activity row moved to 09-20; project count 22 -> 23. Committed and pushed landing, including `app/` (launcher), which had been untracked since 08-26.
- 2026-09-20: Second audit pass, same day. No folders added or deleted since the first. Grid: fingod row moved 09-18 -> 09-20 (month of work pushed; 3 test failures open), added propertyguru and xai-starter rows. All 21 repos with a remote are fully pushed.

## Next
- The "Latest activity" grid is still hand-authored per update; could script it to regenerate from each repo's LATEST.md instead (inferred — no such tooling exists yet).
- `propertyguru` and `llmeval` cards carry a `data-repo` for GitHub repos that don't exist, so their badge fetch 404s. No remote: llmeval (local git only); propertyguru (no git). hock, onbeat, itinmap and agentlab are pushed but private, so they stay without `data-repo`.
