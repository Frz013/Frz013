#!/usr/bin/env python3
"""Profile SVGs: terminal, animated skill icons, stack matrix."""
from profile_core import C, SKILLS, T, esc, star_field, svg


def terminal():
    art = [
        r"       .--.",
        r"      |o_o |",
        r"      |:_/ |",
        r"     //   \ \ ",
        r"    (|     | )",
        r"   /'\_   _/`\ ",
        r"   \___)=(___/",
    ]
    art_svg = "\n".join(T(26, 112 + i * 16, line, size=11.5, fill=C["sky3"]) for i, line in enumerate(art))
    rows = [
        ("Name", "Feroz Prasad Panuluh"),
        ("Role", "Software Engineering Student"),
        ("School", "Institut Teknologi Sepuluh Nopember"),
        ("Location", "Surabaya, Indonesia"),
        ("Learning", "Python · JavaScript · C"),
        ("Backend", "Python"),
        ("Web", "HTML · CSS"),
        ("Tools", "Linux · Git · GitHub · Vim · MySQL"),
        ("Vibe", "Coffee ☕ · Lo-fi playlists"),
    ]
    info = [T(206, 90, "feroz@github", size=11.5, fill=C["sky4"], weight=600),
            '<line x1="206" y1="100" x2="980" y2="100" stroke="#1e3a5f"/>']
    for i, (k, v) in enumerate(rows):
        y = 118 + i * 17
        info.append(T(206, y, k, size=10.5, fill=C["sky3"], weight=600))
        info.append(T(286, y, v, size=10.5, fill=C["pale"]))
    body = f"""
  <rect x="0.5" y="0.5" width="999" height="319" rx="14" fill="url(#tw-bg)" stroke="#1e3a5f"/>
  <path d="M 1 14 Q 1 1 14 1 L 986 1 Q 999 1 999 14 L 999 32 L 1 32 Z" fill="url(#tw-bar)"/>
  <line x1="1" y1="32" x2="999" y2="32" stroke="#1e3a5f"/>
  <circle cx="18" cy="16.5" r="4.5" fill="#38bdf8" fill-opacity="0.9"/>
  <circle cx="33" cy="16.5" r="4.5" fill="#22d3ee" fill-opacity="0.9"/>
  <circle cx="48" cy="16.5" r="4.5" fill="#7dd3fc" fill-opacity="0.9"/>
  <text x="500" y="20" text-anchor="middle" class="mono" font-size="10" fill="#64748b">feroz@frz013: ~ — zsh</text>
  {star_field(7, 26, 1000, 320, avoid=lambda x, y: 40 < y < 300 and (x < 640))}
  <g transform="translate(24, 58)">
    <text x="0" y="0" class="mono" font-size="11.5" fill="#38bdf8" font-weight="600">feroz@frz013</text>
    <text x="104" y="0" class="mono" font-size="11.5" fill="#94a3b8">:~$</text>
    <text x="128" y="0" class="mono" font-size="11.5" fill="#e0f2fe">neofetch --minimal</text>
  </g>
  {art_svg}
  {T(206, 90, "feroz@github.com", size=12, fill=C["sky4"], weight=600)}
  <line x1="206" y1="100" x2="980" y2="100" stroke="#1e3a5f"/>
  {"".join(info)}
  {T(206, 280, "Links", size=10.5, fill=C["sky3"], weight=600)}
  <text x="286" y="280" class="mono" font-size="10.5" fill="#22d3ee">instagram.com/ferfero01011010 · github.com/Frz013</text>
  <g transform="translate(24, 304)">
    <text x="0" y="0" class="mono" font-size="11.5" fill="#38bdf8" font-weight="600">feroz@frz013</text>
    <text x="104" y="0" class="mono" font-size="11.5" fill="#94a3b8">:~$</text>
    <rect x="128" y="-10" width="7" height="12" rx="1" fill="#38bdf8" class="blink"/>
  </g>"""
    defs = """
    <linearGradient id="tw-bg" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#0c1424"/><stop offset="100%" stop-color="#060910"/></linearGradient>
    <linearGradient id="tw-bar" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#101a2e"/><stop offset="100%" stop-color="#0c1424"/></linearGradient>"""
    css = (".blink{animation:tb 1s step-end infinite}"
           "@keyframes tb{0%,50%{opacity:1}51%,100%{opacity:0}}")
    return svg(1000, 320, body, defs, css)


def skill_icons():
    n = len(SKILLS)
    tile, gap = 64, 21
    total = n * tile + (n - 1) * gap
    start = (1000 - total) // 2
    defs = [
        '<linearGradient id="tile" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#101c33"/><stop offset="100%" stop-color="#070d18"/></linearGradient>',
        '<radialGradient id="tglow" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="#38bdf8" stop-opacity="0.35"/><stop offset="100%" stop-color="#38bdf8" stop-opacity="0"/></radialGradient>',
    ]
    tiles = []
    for i, (label, glyph, col) in enumerate(SKILLS):
        x = start + i * (tile + gap)
        delay = f"{i * 0.22:.2f}s"
        gsize = 15 if len(glyph) > 2 else (20 if len(glyph) == 2 else 24)
        tiles.append(f"""
  <g class="bob" style="animation-delay:{delay}">
    <circle cx="{x + tile / 2}" cy="52" r="40" fill="url(#tglow)" opacity="0.5"/>
    <rect x="{x}" y="16" width="{tile}" height="{tile}" rx="15" fill="url(#tile)" stroke="{col}" stroke-opacity="0.65" stroke-width="1.4" class="ring"/>
    <rect x="{x + 4}" y="20" width="{tile - 8}" height="2" rx="1" fill="{col}" opacity="0.75"/>
    <text x="{x + tile / 2}" y="{16 + tile / 2 + gsize * 0.36:.1f}" text-anchor="middle" class="mono" font-size="{gsize}" font-weight="700" fill="{col}">{esc(glyph)}</text>
    <text x="{x + tile / 2}" y="102" text-anchor="middle" class="mono" font-size="9" letter-spacing="0.8" fill="#94a3b8">{esc(label)}</text>
  </g>""")
    body = "\n".join(tiles)
    css = (".bob{animation:bob 3.8s ease-in-out infinite}"
           "@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-4px)}}"
           ".ring{animation:ring 3.2s ease-in-out infinite}"
           "@keyframes ring{0%,100%{stroke-opacity:.35}50%{stroke-opacity:.95}}")
    return svg(1000, 116, body, "\n".join(defs), css)


STACK = [
    ("01 · LANGUAGES", [("Python", 88, "using"), ("JavaScript", 55, "learning"), ("C", 45, "learning")]),
    ("02 · WEB", [("HTML", 72, "using"), ("CSS", 66, "using")]),
    ("03 · SYSTEMS & TOOLS", [("Linux", 76, "using"), ("Git", 82, "using"), ("GitHub", 86, "using"),
                              ("Vim", 70, "using"), ("MySQL", 62, "using"), ("Bash", 58, "using")]),
]


def stack_matrix():
    panels = []
    for p, (title, rows) in enumerate(STACK):
        x = 8 + p * 332
        items = [f'<rect x="{x}" y="8" width="320" height="190" rx="14" fill="url(#sm-bg)" stroke="#1e3a5f"/>',
                 f'<rect x="{x}" y="8" width="320" height="3" rx="1.5" fill="url(#sm-bar)" opacity="0.85"/>',
                 T(x + 20, 38, title, size=10.5, fill=C["sky3"], weight=700, ls="2")]
        for i, (name, pct, status) in enumerate(rows):
            y = 66 + i * 22
            color = C["cyan"] if status == "learning" else C["sky4"]
            items.append(T(x + 20, y, name, size=10.5, fill=C["pale"], weight=600))
            items.append(f'<rect x="{x + 118}" y="{y - 8}" width="124" height="7" rx="3.5" fill="#12233d"/>')
            items.append(f'<rect x="{x + 118}" y="{y - 8}" width="{124 * pct / 100:.1f}" height="7" rx="3.5" fill="url(#sm-fill-{p})"/>')
            items.append(f'<rect x="{x + 252}" y="{y - 14}" width="50" height="16" rx="8" fill="{color}" fill-opacity="0.12" stroke="{color}" stroke-opacity="0.5" stroke-width="0.8"/>')
            items.append(T(x + 277, y - 2.5, status, anchor="middle", size=8, fill=color, ls="0.4"))
        panels.append("".join(items))
    defs = """
    <linearGradient id="sm-bg" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#0c1424"/><stop offset="100%" stop-color="#060910"/></linearGradient>
    <linearGradient id="sm-bar" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#22d3ee"/><stop offset="100%" stop-color="#0ea5e9" stop-opacity="0"/></linearGradient>
    <linearGradient id="sm-fill-0" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#0ea5e9"/><stop offset="100%" stop-color="#7dd3fc"/></linearGradient>
    <linearGradient id="sm-fill-1" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#0891b2"/><stop offset="100%" stop-color="#22d3ee"/></linearGradient>
    <linearGradient id="sm-fill-2" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#0284c7"/><stop offset="100%" stop-color="#38bdf8"/></linearGradient>"""
    return svg(1000, 206, "\n".join(panels), defs)
