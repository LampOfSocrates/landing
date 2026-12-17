"""Read-only helper for the update-landing skill. Run from anywhere.

    python .claude/skills/update-landing/scan.py           digest of sibling projects
    python .claude/skills/update-landing/scan.py --all     include unchanged ones
    python .claude/skills/update-landing/scan.py --check   validate index.html before committing
"""
import html
import re
import subprocess
import sys
from datetime import date, timedelta
from pathlib import Path

LANDING = Path(__file__).resolve().parents[3]
ROOT = LANDING.parent
NEW_WITHIN = timedelta(days=120)
# Coursework, raw recordings, generated ports: never on the public page.
EXCLUDE = {"EEEM030-sound", "sound", "vrtower-unity"}
# Commits made across every repo for this page's benefit; not project activity.
NOISE = re.compile(r"landing page card|Add LATEST\.md project status", re.I)
WORDS = ("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen "
         "sixteen seventeen eighteen nineteen").split()
PRIVATE = {
    "money amount": r"[£$€]\s?\d",
    "email address": r"[\w.+-]+@[\w-]+\.\w+",
    "Windows or home path": r"[A-Z]:\\|/Users/|/home/",
    "key-like string": r"\b(?:sk|ghp|gho|AKIA|AIza)[-_A-Za-z0-9]{12,}",
}


def run(*cmd, cwd):
    try:
        r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=30)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return r.stdout.strip() if r.returncode == 0 else None


def rows(page):
    """[(name, date, text)] from the Latest activity grid, in page order."""
    out = []
    for block in re.split(r'<div class="latest-row">', page)[1:]:
        name = re.search(r'class="latest-name">([^<]+)', block)
        day = re.search(r'class="latest-date">([^<]+)', block)
        body = re.search(r'<div class="latest-desc">(.*?)</div>', block, re.S)
        out.append((name[1] if name else "?", day[1] if day else "", body[1] if body else ""))
    return out


def section(text, title):
    m = re.search(rf"^## {title}\b.*?\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    return m[1].strip() if m else ""


def visibility(repo):
    if run("git", "remote", "get-url", "origin", cwd=repo) is None:
        return "no remote"
    return (run("gh", "repo", "view", "--json", "visibility", "-q", ".visibility", cwd=repo) or "unknown").lower()


def scan(show_all):
    shown = {name: day for name, day, _ in rows((LANDING / "index.html").read_text(encoding="utf-8"))}
    found = []
    for repo in sorted(p for p in ROOT.iterdir() if p.is_dir() and p != LANDING and p.name not in EXCLUDE and not p.name.startswith(".")):
        latest = repo / "LATEST.md"
        text = latest.read_text(encoding="utf-8", errors="replace") if latest.exists() else ""
        has_git = (repo / ".git").exists()
        log = (run("git", "log", "-15", "--format=%cs %s", cwd=repo) or "").splitlines() if has_git else []
        commits = [c for c in log if not NOISE.search(c)]
        recent = section(text, "Recently tried")
        days = [c[:10] for c in commits[:1]] + re.findall(r"^\s*[-*]\s*\**(\d{4}-\d\d-\d\d)", recent, re.M)
        active = max(days, default="")
        row = shown.get(repo.name)
        if row:
            state = "CHANGED" if active > row else "same"
        else:
            state = "NEW" if active and date.fromisoformat(active) >= date.today() - NEW_WITHIN else "no row"
        found.append((active, repo, state, row, has_git, commits, text, recent))

    for active, repo, state, row, has_git, commits, text, recent in sorted(found, key=lambda f: f[0], reverse=True):
        if not show_all and state not in ("CHANGED", "NEW"):
            print(f"{state:8} {repo.name}  active {active or '?'}  row {row or '-'}")
            continue
        print(f"\n===== {state} {repo.name}  active {active or '?'}  row {row or '-'}")
        if has_git:
            dirty = len((run("git", "status", "--short", cwd=repo) or "").splitlines())
            ahead = run("git", "rev-list", "--count", "@{u}..HEAD", cwd=repo)
            print(f"git: {visibility(repo)}, {dirty} uncommitted, {ahead if ahead is not None else '?'} unpushed")
        else:
            print("git: not a repo")
        for c in commits[:6]:
            print("  " + c[:150])
        for title, body, cap in (("what", section(text, "What this is"), 600), ("where", section(text, "Where it runs"), 500),
                                 ("recent", recent, 2200), ("next", section(text, "Next"), 1200)):
            if body:
                print(f"[{title}] {body[:cap]}")
        if not text:
            print("no LATEST.md")


def check():
    page = (LANDING / "index.html").read_text(encoding="utf-8")
    grid = rows(page)
    problems = []
    days = [d for _, d, _ in grid]
    if days != sorted(days, reverse=True):
        problems.append("activity rows are not newest first")
    for name, day, body in grid:
        if not re.fullmatch(r"\d{4}-\d\d-\d\d", day) or day > date.today().isoformat():
            problems.append(f"{name}: bad date {day!r}")
        if 'class="latest-what"' not in body:
            problems.append(f"{name}: no latest-what line")
        plain = html.unescape(re.sub(r"<[^>]+>", " ", body))
        if len(plain.split()) > 85:
            problems.append(f"{name}: {len(plain.split())} words, keep it under 85")
        for label, pattern in PRIVATE.items():
            if re.search(pattern, plain):
                problems.append(f"{name}: looks like a {label}")
    names = [n for n, _, _ in grid]
    problems += [f"{n}: listed twice" for n in {n for n in names if names.count(n) > 1}]
    problems += [f"{n}: on the exclude list" for n in names if n in EXCLUDE]

    cards = len(re.findall(r'<article class="card ', page))
    tens, unit = divmod(cards, 10)
    word = WORDS[cards] if cards < 20 else ("", "", "twenty", "thirty", "forty", "fifty")[tens] + (f"-{WORDS[unit]}" if unit else "")
    if f"{word} side projects" not in page.lower():
        problems.append(f"hero count should say {word.capitalize()} ({cards} cards)")
    print("\n".join("PROBLEM " + p for p in problems) or f"OK: {len(grid)} rows, {cards} cards")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if "--check" in sys.argv:
        sys.exit(check())
    scan("--all" in sys.argv)
