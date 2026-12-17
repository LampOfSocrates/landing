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
- "Latest activity" grid at the top: what each project is, what changed, what's next; refreshed with the `/update-landing` skill
- `app/` desktop launcher: one section per project (vsal media browser/data table, fingod, landing, vsal cli) with a timestamped log panel underneath recording every button press and its outcome

## Recently tried
- 2026-12-17: New repo skill `/update-landing` (`.claude/skills/update-landing/`: SKILL.md plus a read-only `scan.py`, with `--check` for the page) and its first run. Activity rows now have up to three parts: what it is, what changed, Next. Updated fingod, agentlab, awesome_interviews and video-saliency; added rows, no cards, for second-wind and vrtower (both got private GitHub repos later the same day, as did awesome_interviews, so all three now qualify for cards). Cards: fingod description and port (47816); agentlab points at agentic-ai-lab.org.uk and loses its Mirror button (404). Still 24 cards. Left out on purpose: EEEM030-sound, sound, vrtower-unity. Then removed the Repo buttons that led to private repos (fingod, xai-starter, propertyguru, video-saliency), and cards without `data-repo` now sort by `data-fallback-date` instead of always coming last.
- 2026-12-03: Caught up with siblings. agentlab: activity row to 12-03, card gains a Mirror button (lampofsocrates.github.io/agent-lab) and loses its Repo button, which pointed at the private repo; fallback date 12-03. hock: row and card now cover `stride/` (human running coach), worded without the demo/licence detail. awesome_interviews: activity row only, no card (not a git repo yet). Left out on purpose: EEEM030-sound (coursework, private) and sound (a lecture recording, not a project). Still 24 cards. Committed and pushed.
- 2026-10-04: agentlab activity row and card refreshed from its LATEST.md (collapsible panes, animated walkthroughs + quizzes, typing console with trace tab, uptime "probe internal" attack + G8 argument policy, see-the-code per agent, load-test latency fix); fallback date 10-04. Committed and pushed.
- 2026-09-29: Added agentlab card (`.card--agentlab`, `icons/agentlab.svg`, no `data-repo` because private; Live button to agentic-ai-lab.pages.dev), activity row, count 23 -> 24. Committed and pushed.
- 2026-09-20: itinmap got its first commit and a private GitHub repo, then a card here (`.card--itinmap`, `icons/itinmap.svg`, no `data-repo` because private); activity row moved to 09-20; project count 22 -> 23. Committed and pushed landing, including `app/` (launcher), which had been untracked since 08-26.

## Next
- Ten more Repo buttons return 404 to visitors: afterglow, asyncq, cine_nova, DIRT, fx-algo, journey-replayer, llmeval, moneycompass, nbstream, rl-starter. Remove them or make the repos public.
- `llmeval` has a `data-repo` but no GitHub repo (local git only), so its badge fetch 404s. hock, onbeat, itinmap and agentlab are private, so they stay without `data-repo`.
