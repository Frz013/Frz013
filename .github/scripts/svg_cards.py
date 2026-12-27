#!/usr/bin/env python3
"""Selected-work project cards."""
import re
import textwrap

from profile_core import C, PROJECTS, T, esc, svg


def _slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def project_card(project, stars=0, forks=0):
    slug = _slug(project["title"])
    accent = project["accent"]
    defs = f"""
    <linearGradient id="bg-{slug}" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#0c1424"/><stop offset="100%" stop-color="#060910"/></linearGradient>
    <linearGradient id="bar-{slug}" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="440" y2="0"><stop offset="0%" stop-color="{accent}"/><stop offset="100%" stop-color="#0ea5e9"/></linearGradient>
    <linearGradient id="sheen-{slug}" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#fff" stop-opacity="0"/><stop offset="50%" stop-color="#fff" stop-opacity="0.08"/><stop offset="100%" stop-color="#fff" stop-opacity="0"/></linearGradient>
    <radialGradient id="neb-{slug}" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="{accent}" stop-opacity="0.24"/><stop offset="60%" stop-color="#0284c7" stop-opacity="0.08"/><stop offset="100%" stop-color="#060910" stop-opacity="0"/></radialGradient>
    <radialGradient id="core-{slug}" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="#ffffff" stop-opacity="1"/><stop offset="35%" stop-color="{accent}" stop-opacity="0.7"/><stop offset="100%" stop-color="#0ea5e9" stop-opacity="0"/></radialGradient>
    <clipPath id="c-{slug}"><rect width="440" height="160" rx="14"/></clipPath>"""
    css = (f".n{{font-family:'Inter',-apple-system,'Segoe UI',Arial,sans-serif;font-size:18px;font-weight:700;fill:#f8fafc}}"
           f".d{{font-family:'Inter',-apple-system,'Segoe UI',Arial,sans-serif;font-size:12.5px;fill:#94a3b8}}"
           f".m{{font-family:'JetBrains Mono','SF Mono',Menlo,Consolas,monospace;font-size:11px;fill:#bae6fd}}"
           f".b{{animation:p 3.4s ease-in-out infinite}}@keyframes p{{0%,100%{{stroke-opacity:.32}}50%{{stroke-opacity:.95}}}}"
           f".s{{animation:sw 5.5s ease-in-out infinite}}@keyframes sw{{0%{{transform:translateX(-80px)}}60%,100%{{transform:translateX(520px)}}}}"
           f".dot{{animation:dp 2.6s ease-in-out infinite}}@keyframes dp{{0%,100%{{opacity:1}}50%{{opacity:.35}}}}"
           f".spin-cw{{animation:scw 22s linear infinite}}@keyframes scw{{from{{transform:rotate(0deg)}}to{{transform:rotate(360deg)}}}}"
           f".spin-ccw{{animation:sccw 30s linear infinite}}@keyframes sccw{{from{{transform:rotate(360deg)}}to{{transform:rotate(0deg)}}}}"
           f".const-flow{{stroke-dasharray:28 220;stroke-dashoffset:248;animation:cflow 4.2s ease-in-out infinite}}"
           f"@keyframes cflow{{0%{{stroke-dashoffset:248;opacity:0}}15%{{opacity:.95}}85%{{opacity:.9}}100%{{stroke-dashoffset:-28;opacity:0}}}}"
           f".core-pulse{{animation:cp 3.2s ease-in-out infinite}}@keyframes cp{{0%,100%{{opacity:.95}}50%{{opacity:.4}}}}")
    lines = textwrap.wrap(project["desc"], width=47)[:2]
    desc_svg = "".join(T(22, 66 + i * 17, line, cls="d", size=12.5) for i, line in enumerate(lines))
    star_svg = T(418, 142, f"★ {stars}", anchor="end", size=11, fill="#fbbf24")
    fork_svg = T(352, 142, f"⑂ {forks}", anchor="end", size=11, fill=C["muted"]) if forks else ""
    body = f"""
  <g clip-path="url(#c-{slug})">
    <rect width="440" height="160" fill="url(#bg-{slug})"/>
    <rect width="440" height="3.5" fill="url(#bar-{slug})"/>
    <rect x="0" y="0" width="70" height="160" fill="url(#sheen-{slug})" class="s"/>
    <g transform="translate(370, 82)">
      <circle r="54" fill="url(#neb-{slug})"/>
      <circle r="44" fill="none" stroke="{accent}" stroke-opacity="0.24" stroke-width="1" stroke-dasharray="3 5" class="spin-cw"/>
      <circle r="30" fill="none" stroke="#0ea5e9" stroke-opacity="0.3" stroke-width="1" stroke-dasharray="2 4" class="spin-ccw"/>
      <polygon points="0,-34 29,-17 29,17 0,34 -29,17 -29,-17" fill="none" stroke="{accent}" stroke-opacity="0.65" stroke-width="1.2"/>
      <polygon points="0,-34 29,-17 29,17 0,34 -29,17 -29,-17" fill="none" stroke="#ffffff" stroke-width="1.8" class="const-flow"/>
      <line x1="0" y1="-34" x2="0" y2="34" stroke="{accent}" stroke-opacity="0.25" stroke-dasharray="2 3"/>
      <line x1="-29" y1="-17" x2="29" y2="17" stroke="{accent}" stroke-opacity="0.25" stroke-dasharray="2 3"/>
      <circle cx="0" cy="-34" r="2.6" fill="#ffffff" class="tw"/>
      <circle cx="29" cy="-17" r="2.2" fill="{accent}" class="tw" style="animation-delay:.5s"/>
      <circle cx="29" cy="17" r="2.6" fill="#bae6fd" class="tw" style="animation-delay:1s"/>
      <circle cx="0" cy="34" r="2.2" fill="#ffffff" class="tw" style="animation-delay:1.5s"/>
      <circle cx="-29" cy="17" r="2.5" fill="{accent}" class="tw" style="animation-delay:2s"/>
      <circle cx="-29" cy="-17" r="2.2" fill="#bae6fd" class="tw" style="animation-delay:2.5s"/>
      <circle r="13" fill="url(#core-{slug})" class="core-pulse"/>
      <path d="M 0 -10 L 1.2 -1.2 L 10 0 L 1.2 1.2 L 0 10 L -1.2 1.2 L -10 0 L -1.2 -1.2 Z" fill="#ffffff" fill-opacity="0.9"/>
      <circle r="3" fill="#ffffff"/>
    </g>
  </g>
  <rect x="0.75" y="0.75" width="438.5" height="158.5" rx="13.5" fill="none" stroke="{accent}" stroke-width="1.4" class="b"/>
  {T(22, 40, project["title"], cls="n", size=18, weight=700)}
  {desc_svg}
  <circle cx="28" cy="138" r="4.8" fill="{accent}" class="dot"/>
  <text x="40" y="142" class="m" font-size="11">{esc(project["tech"])}</text>
  {fork_svg}{star_svg}"""
    return svg(440, 160, body, defs, css)


def cards(data):
    out = {}
    for project in PROJECTS:
        repo = project["repo"]
        stars = data["stars_by_repo"].get(repo, 0) or 0
        forks = data.get("forks_by_repo", {}).get(repo, 0) or 0
        name = f"card-{_slug(project['title']).replace('-', '')}.svg"
        out[name] = project_card(project, stars, forks)
    return out
