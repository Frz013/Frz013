#!/usr/bin/env python3
"""Shared palette, GitHub data fetching and SVG helpers for Frz013's profile."""
import datetime
import html
import json
import os
import random
import re
import urllib.parse
import urllib.request

USER = "Frz013"
TOKEN = os.environ.get("GITHUB_TOKEN", "").strip()
TIMEOUT = 25

# Cyan/skyblue palette on dark obsidian.
C = dict(
    bg="#09090b", panel="#0c1424", panel2="#0f172a", border="#1e3a5f",
    deep="#075985", sky6="#0284c7", sky5="#0ea5e9", sky4="#38bdf8",
    sky3="#7dd3fc", cyan="#22d3ee", pale="#e0f2fe", soft="#bae6fd",
    muted="#94a3b8", dim="#64748b", white="#f8fafc",
)
MONO = "'JetBrains Mono','SF Mono',Menlo,Consolas,monospace"
SANS = "'Inter',-apple-system,'Segoe UI',Arial,sans-serif"

BASE_CSS = (
    f".mono{{font-family:{MONO}}}"
    f".sans{{font-family:{SANS}}}"
    ".tw{animation:tw 2.8s ease-in-out infinite}"
    "@keyframes tw{0%,100%{opacity:1}50%{opacity:.25}}"
)

PROJECTS = [
    dict(repo="Frz013/Chisa", title="Chisa",
         url="https://github.com/Frz013/Chisa",
         desc="HyDE theme inspired by Chisa from Wuthering Waves — calm Tokyo Night aesthetic.",
         tech="HyDE theme", accent=C["sky4"]),
    dict(repo="FP-PmPL-M-2026/pmpl-final-Kelompok_16", title="Langit Kita",
         url="https://github.com/FP-PmPL-M-2026/pmpl-final-Kelompok_16",
         desc="Python CLI weather checker powered by live Open-Meteo data. Team course project.",
         tech="Python · Open-Meteo", accent=C["cyan"]),
    dict(repo="Frz013/Library", title="Library",
         url="https://github.com/Frz013/Library",
         desc="Python CLI reading-list manager with add, update, remove, and detail views on MySQL.",
         tech="Python · MySQL", accent=C["sky5"]),
    dict(repo="Frz013/ChatBotPy", title="ChatBotPy",
         url="https://github.com/Frz013/ChatBotPy",
         desc="Discord AI bot for chat, image editing, VPS status monitoring, and SQLite tasks.",
         tech="Python · discord.py", accent=C["sky3"]),
]

SKILLS = [
    ("Python", "Py", C["sky4"]), ("JavaScript", "JS", C["sky3"]),
    ("C", "C", C["cyan"]), ("HTML", "<>", C["sky4"]), ("CSS", "{ }", C["sky3"]),
    ("Linux", "LNX", C["cyan"]), ("Git", "GIT", C["sky5"]),
    ("GitHub", "GH", C["sky4"]), ("Vim", "VIM", C["sky3"]),
    ("MySQL", "SQL", C["cyan"]), ("Bash", "SH", C["sky5"]),
]

RADAR_AXES = [("PYTHON", 75), ("JAVASCRIPT", 45), ("C", 40),
              ("HTML · CSS", 55), ("GIT", 65), ("LINUX", 65)]


def esc(value):
    return html.escape(str(value), quote=True)


def fetch(url, raw=False):
    headers = {"User-Agent": "frz013-profile-builder", "Accept": "*/*"}
    if url.startswith("/"):
        url = "https://api.github.com" + url
    if TOKEN and "api.github.com" in url:
        headers["Authorization"] = f"Bearer {TOKEN}"
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            text = resp.read().decode("utf-8", "replace")
        return text if raw else json.loads(text)
    except Exception as exc:  # network/rate-limit: keep going with fallbacks
        print(f"warn: GET {url}: {exc}", flush=True)
        return None


def parse_contributions():
    raw = fetch(f"https://github.com/users/{USER}/contributions", raw=True)
    if not raw:
        return []
    counts = {}
    for m in re.finditer(r'<tool-tip[^>]*for="([^"]+)"[^>]*>(.*?)</tool-tip>', raw, re.S):
        text = html.unescape(re.sub("<[^>]+>", "", m.group(2)))
        hit = re.search(r"(\d+)\s+contribution", text)
        counts[m.group(1)] = int(hit.group(1)) if hit else 0
    days = []
    for m in re.finditer(r"<td\b[^>]*>", raw):
        tag = m.group(0)
        if "ContributionCalendar-day" not in tag:
            continue
        date = re.search(r'data-date="([\d-]+)"', tag)
        level = re.search(r'data-level="(\d)"', tag)
        ident = re.search(r'id="([^"]+)"', tag)
        if not (date and level and ident):
            continue
        days.append(dict(date=datetime.date.fromisoformat(date.group(1)),
                         level=int(level.group(1)),
                         count=counts.get(ident.group(1), 0)))
    days.sort(key=lambda d: d["date"])
    return days


def collect():
    user = fetch(f"/users/{USER}") or {}
    repos = fetch(f"/users/{USER}/repos?per_page=100&sort=pushed") or []
    owned = [r for r in repos if not r.get("fork") and r.get("name") != USER]
    search = fetch("/search/issues?q=" + urllib.parse.quote(
        f"is:pr is:merged author:{USER} -user:{USER}") + "&per_page=50") or {}
    prs = search.get("items", [])
    languages = {}
    for r in owned:
        langs = fetch(r.get("languages_url", "")) if r.get("languages_url") else None
        if isinstance(langs, dict):
            for name, size in langs.items():
                languages[name] = languages.get(name, 0) + int(size)
    stars_by_repo = {r.get("full_name"): r.get("stargazers_count", 0) for r in repos}
    forks_by_repo = {r.get("full_name"): r.get("forks_count", 0) for r in repos}
    for p in PROJECTS:
        if p["repo"] not in stars_by_repo:
            meta = fetch(f"/repos/{p['repo']}") or {}
            stars_by_repo[p["repo"]] = meta.get("stargazers_count", 0)
            forks_by_repo[p["repo"]] = meta.get("forks_count", 0)
    contributions = parse_contributions()
    total_stars = sum(r.get("stargazers_count", 0) for r in owned)
    joined = user.get("created_at", "")
    try:
        joined = datetime.datetime.fromisoformat(joined.replace("Z", "+00:00")).strftime("%b %Y")
    except ValueError:
        joined = "Feb 2024"
    return dict(
        user=user, repos=repos, owned=owned, prs=prs, languages=languages,
        contributions=contributions, stars_by_repo=stars_by_repo,
        forks_by_repo=forks_by_repo, joined=joined,
        public_repos=user.get("public_repos", len(repos)) or len(repos),
        followers=user.get("followers", 0), following=user.get("following", 0),
        total_stars=total_stars, merged_prs=len(prs),
        contrib_total=sum(d["count"] for d in contributions),
    )


def T(x, y, text, *, cls="mono", size=11, fill=None, weight=None,
      anchor=None, ls=None, opacity=None, extra=""):
    attrs = [f'x="{x}"', f'y="{y}"', f'class="{cls}"', f'font-size="{size}"']
    if fill:
        attrs.append(f'fill="{fill}"')
    if weight:
        attrs.append(f'font-weight="{weight}"')
    if anchor:
        attrs.append(f'text-anchor="{anchor}"')
    if ls:
        attrs.append(f'letter-spacing="{ls}"')
    if opacity is not None:
        attrs.append(f'opacity="{opacity}"')
    return f'<text {" ".join(attrs)}{extra}>{esc(text)}</text>'


def star_field(seed, count, width, height, avoid=None):
    rnd = random.Random(seed)
    out = []
    for i in range(count):
        x, y = rnd.uniform(0, width), rnd.uniform(0, height)
        if avoid and avoid(x, y):
            continue
        r = rnd.choice([0.7, 0.8, 1.0, 1.2, 1.6, 2.0])
        color = rnd.choice([C["sky3"], C["soft"], C["white"], C["cyan"], C["pale"]])
        opacity = rnd.uniform(0.2, 0.85)
        cls = ' class="tw"' if i % 3 == 0 else ""
        delay = f' style="animation-delay:{rnd.uniform(0, 3):.2f}s"' if cls else ""
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" '
                   f'fill="{color}" opacity="{opacity:.2f}"{cls}{delay}/>')
    return "\n".join(out)


def style(extra=""):
    return f"<style>{BASE_CSS}{extra}</style>"


def svg(width, height, body, defs, extra_css=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
            f'width="{width}" height="{height}">\n'
            f'  <defs>\n{defs}\n  </defs>\n  {style(extra_css)}\n{body}\n</svg>\n')
