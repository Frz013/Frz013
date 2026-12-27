#!/usr/bin/env python3
"""Static-ish profile SVGs: banner, telemetry bar, hero, trophy, divider, footer."""
from profile_core import C, T, esc, star_field, style, svg

DIVIDER = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 24" width="1000" height="24">
  <defs>
    <linearGradient id="divgrad" gradientUnits="userSpaceOnUse" x1="20" y1="0" x2="980" y2="0">
      <stop offset="0%" stop-color="#22d3ee" stop-opacity="0"/>
      <stop offset="22%" stop-color="#22d3ee" stop-opacity="0.9"/>
      <stop offset="50%" stop-color="#38bdf8" stop-opacity="1"/>
      <stop offset="78%" stop-color="#7dd3fc" stop-opacity="0.9"/>
      <stop offset="100%" stop-color="#7dd3fc" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="orb" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="40%" stop-color="#7dd3fc" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="#0ea5e9" stop-opacity="0"/>
    </radialGradient>
    <filter id="soft" filterUnits="userSpaceOnUse" x="0" y="0" width="1000" height="24">
      <feGaussianBlur stdDeviation="2.5"/>
    </filter>
    <style>
      .travel { animation: travel 5s ease-in-out infinite alternate; }
      @keyframes travel { from { transform: translateX(-380px); } to { transform: translateX(380px); } }
      .twinkle { animation: tw 2.4s ease-in-out infinite; }
      @keyframes tw { 0%,100% { opacity: 1; } 50% { opacity: .35; } }
    </style>
  </defs>
  <rect x="20" y="9" width="960" height="6" rx="3" fill="url(#divgrad)" filter="url(#soft)" opacity="0.65"/>
  <rect x="20" y="10.75" width="960" height="2.5" rx="1.25" fill="url(#divgrad)"/>
  <g class="travel"><circle cx="500" cy="12" r="9" fill="url(#orb)"/></g>
  <path d="M500 3 L502.2 9.8 L509 12 L502.2 14.2 L500 21 L497.8 14.2 L491 12 L497.8 9.8 Z" fill="#bae6fd" class="twinkle"/>
</svg>
"""


def telemetry_bar():
    body = f"""
  <rect width="1000" height="40" rx="8" fill="url(#bar-bg)"/>
  <g clip-path="url(#bar-clip)"><rect x="0" y="0" width="220" height="40" fill="url(#sweep-light)" class="beam"/></g>
  <rect x="0.5" y="0.5" width="999" height="39" rx="7.5" fill="none" stroke="#1e3a5f"/>
  <g transform="translate(24, 24)">
    <circle cx="0" cy="-3.5" r="3" fill="#38bdf8" class="dot"/>
    <text x="12" y="0" class="mono" font-size="10" letter-spacing="1.4" fill="#94a3b8"><tspan fill="#7dd3fc" font-weight="600">LIVE TELEMETRY</tspan> · PYTHON · JAVASCRIPT · C · LINUX · VIM</text>
  </g>
  <g transform="translate(640, 24)">
    <circle cx="0" cy="-3.5" r="2.6" fill="#22d3ee" class="dot-delay"/>
    <text x="12" y="0" class="mono" font-size="10" letter-spacing="1.4" fill="#94a3b8">TAURUS ♉ · <tspan fill="#7dd3fc" font-weight="600">α TAU 04h 36m / +16° 31′</tspan></text>
  </g>"""
    defs = """
    <linearGradient id="bar-bg" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#09090b"/><stop offset="50%" stop-color="#0c1424"/><stop offset="100%" stop-color="#09090b"/>
    </linearGradient>
    <linearGradient id="sweep-light" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#38bdf8" stop-opacity="0"/><stop offset="50%" stop-color="#7dd3fc" stop-opacity="0.18"/><stop offset="100%" stop-color="#38bdf8" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="bar-clip"><rect width="1000" height="40" rx="8"/></clipPath>"""
    css = (".dot{animation:blink 2.2s ease-in-out infinite}"
           ".dot-delay{animation:blink 2.2s ease-in-out 1.1s infinite}"
           ".beam{animation:beamMove 5.5s ease-in-out infinite}"
           "@keyframes blink{0%,100%{opacity:1}50%{opacity:.2}}"
           "@keyframes beamMove{0%{transform:translateX(-240px)}100%{transform:translateX(1040px)}}")
    return svg(1000, 40, body, defs, css)


def banner():
    pts = [(640, 96, 3, C["sky3"]), (688, 128, 4, C["white"]), (735, 112, 3, C["cyan"]),
           (782, 142, 4, C["sky4"]), (832, 118, 5, C["sky4"]), (888, 84, 4, C["sky4"]),
           (712, 164, 3, C["sky3"]), (760, 88, 2.5, C["soft"])]
    segs = [(640, 96, 688, 128), (688, 128, 735, 112), (735, 112, 782, 142),
            (782, 142, 832, 118), (832, 118, 888, 84), (735, 112, 760, 88),
            (688, 128, 712, 164)]
    lines = "".join(f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="url(#cline)" stroke-width="1.2" stroke-opacity="0.7"/>' for a, b, c, d in segs)
    nodes = "".join(
        f'<circle cx="{x}" cy="{y}" r="{r + 3}" fill="{col}" opacity="0.18"/>'
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" class="tw" style="animation-delay:{i * 0.35:.2f}s"/>'
        for i, (x, y, r, col) in enumerate(pts))
    left_glow = (f'<circle cx="832" cy="118" r="26" fill="url(#aldebaran)"/>'
                 f'<circle cx="832" cy="118" r="4.5" fill="#ffffff"/>'
                 + T(848, 112, "α TAU", size=9, fill=C["sky3"], ls="1.2")
                 + T(848, 126, "ALDEBARAN", size=8, fill=C["dim"], ls="1")
                 + T(600, 212, "CONSTELLATION · ALDEBARAN", size=10, fill=C["sky3"], ls="2.2"))
    body = f"""
  <rect width="1000" height="280" rx="18" fill="url(#bg)"/>
  <ellipse cx="790" cy="130" rx="250" ry="160" fill="url(#nebula-cyan)"/>
  <ellipse cx="560" cy="40" rx="230" ry="130" fill="url(#nebula-sky)"/>
  <ellipse cx="960" cy="250" rx="150" ry="120" fill="url(#nebula-deep)"/>
  {star_field(13, 95, 1000, 280, avoid=lambda x, y: x < 560 and 40 < y < 260)}
  <g opacity="0.85">{lines}{nodes}{left_glow}</g>
  <rect x="0.75" y="0.75" width="998.5" height="278.5" rx="17.25" fill="none" stroke="#1e3a5f" stroke-opacity="0.8"/>
  <g transform="translate(56, 76)">
    <circle cx="4" cy="-4" r="3.2" fill="#38bdf8" class="tw"/>
    <text x="16" y="0" class="mono" font-size="11" letter-spacing="3" fill="#7dd3fc" font-weight="700">FRZ013 OBSERVATORY · SOFTWARE ENGINEERING STUDENT</text>
  </g>
  <text x="54" y="156" class="sans" font-size="70" font-weight="800" fill="url(#namegrad)" letter-spacing="-1.5">Feroz</text>
  <text x="58" y="190" class="mono" font-size="15" letter-spacing="2.2" fill="#e0f2fe">FEROZ PRASAD PANULUH</text>
  <line x1="58" y1="204" x2="470" y2="204" stroke="url(#rule)" stroke-width="1"/>
  <text x="58" y="228" class="mono" font-size="11.5" letter-spacing="1.2" fill="#94a3b8">Python · JavaScript · C · Linux · Vim</text>
  <text x="58" y="252" class="mono" font-size="10" letter-spacing="1.6" fill="#64748b">SURABAYA, INDONESIA · INSTITUT TEKNOLOGI SEPULUH NOPEMBER</text>"""
    defs = """
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#09090b"/><stop offset="50%" stop-color="#0c1424"/><stop offset="100%" stop-color="#070b14"/>
    </linearGradient>
    <radialGradient id="nebula-cyan" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#22d3ee" stop-opacity="0.2"/><stop offset="45%" stop-color="#0284c7" stop-opacity="0.08"/><stop offset="100%" stop-color="#09090b" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="nebula-sky" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#38bdf8" stop-opacity="0.16"/><stop offset="100%" stop-color="#09090b" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="nebula-deep" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#0369a1" stop-opacity="0.2"/><stop offset="100%" stop-color="#09090b" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="aldebaran" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0.95"/><stop offset="30%" stop-color="#7dd3fc" stop-opacity="0.65"/><stop offset="100%" stop-color="#0284c7" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="cline" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#22d3ee" stop-opacity="0.35"/><stop offset="50%" stop-color="#7dd3fc" stop-opacity="0.85"/><stop offset="100%" stop-color="#38bdf8" stop-opacity="0.95"/>
    </linearGradient>
    <linearGradient id="namegrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#f0f9ff"/><stop offset="45%" stop-color="#7dd3fc"/><stop offset="100%" stop-color="#0ea5e9"/>
    </linearGradient>
    <linearGradient id="rule" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#38bdf8"/><stop offset="100%" stop-color="#38bdf8" stop-opacity="0"/>
    </linearGradient>"""
    return svg(1000, 280, body, defs)


HERO_SERIES = [
    ("#7dd3fc", "#0ea5e9", "#075985"),
    ("#67e8f9", "#0891b2", "#164e63"),
    ("#bae6fd", "#0284c7", "#0c4a6e"),
    ("#a5f3fc", "#22d3ee", "#155e75"),
]


def hero_stats(data):
    merged = data["merged_prs"] or 0
    n_projects = 4
    n_repos = data["public_repos"] or 8
    stars = data["total_stars"] or 0
    cards = [(merged, "MERGED PRs", "in other people's projects"),
             (n_projects, "PROJECTS", "selected works shipped"),
             (n_repos, "PUBLIC REPOS", "open repositories"),
             (stars, "STARS", "across public repos")]
    defs = [
        '<linearGradient id="card-bg" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#0c1424"/><stop offset="100%" stop-color="#060910"/></linearGradient>',
        '<linearGradient id="sheen" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#fff" stop-opacity="0"/><stop offset="50%" stop-color="#fff" stop-opacity="0.1"/><stop offset="100%" stop-color="#fff" stop-opacity="0"/></linearGradient>',
    ]
    for i, (a, b, border) in enumerate(HERO_SERIES):
        defs.append(f'<linearGradient id="g{i}" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="{a}"/><stop offset="100%" stop-color="{b}"/></linearGradient>')
        defs.append(f'<filter id="glow{i}" x="-30%" y="-40%" width="160%" height="180%"><feGaussianBlur stdDeviation="5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>')
        defs.append(f'<clipPath id="clip{i}"><rect width="236" height="132" rx="14"/></clipPath>')
    groups = []
    for i, (num, label, sub) in enumerate(cards):
        x = 8 + i * 248
        col, col2, border = HERO_SERIES[i]
        delay = f"{i * 0.35:.2f}s"
        groups.append(f"""
  <g transform="translate({x},8)">
    <rect width="236" height="132" rx="14" fill="url(#card-bg)" stroke="{border}" stroke-opacity="0.7" class="pulse" style="animation-delay:{delay}"/>
    <rect x="1" y="1" width="234" height="130" rx="13" fill="none" stroke="url(#g{i})" stroke-opacity="0.55"/>
    <g opacity="0.65">
      <path d="M 20 30 L 36 18 L 54 26 L 70 16" fill="none" stroke="{col}" stroke-opacity="0.5" stroke-width="0.9"/>
      <circle cx="20" cy="30" r="1.8" fill="{col}" class="tw"/><circle cx="36" cy="18" r="1.5" fill="#fff" class="tw" style="animation-delay:0.6s"/>
      <circle cx="54" cy="26" r="1.6" fill="{col2}" class="tw" style="animation-delay:1.2s"/><circle cx="70" cy="16" r="1.4" fill="{col}" class="tw" style="animation-delay:1.7s"/>
      <path d="M 214 20 L 215.2 26.8 L 222 28 L 215.2 29.2 L 214 36 L 212.8 29.2 L 206 28 L 212.8 26.8 Z" fill="{col}" class="tw" style="animation-delay:{delay}"/>
      <circle cx="198" cy="112" r="1.5" fill="{col}" class="tw" style="animation-delay:0.9s"/>
      <circle cx="216" cy="100" r="1.8" fill="#fff" class="tw" style="animation-delay:1.4s"/>
      <line x1="198" y1="112" x2="216" y2="100" stroke="{col2}" stroke-opacity="0.4" stroke-width="0.8"/>
    </g>
    <text x="118" y="68" text-anchor="middle" class="sans" font-size="50" font-weight="800" fill="url(#g{i})" filter="url(#glow{i})" letter-spacing="-1">{esc(num)}</text>
    <text x="118" y="96" text-anchor="middle" class="mono" font-size="12" letter-spacing="3" font-weight="700" fill="{col}">{esc(label)}</text>
    <text x="118" y="114" text-anchor="middle" class="mono" font-size="10" fill="#94a3b8" letter-spacing="0.6">{esc(sub)}</text>
    <rect x="-80" y="0" width="60" height="132" fill="url(#sheen)" class="sweep" style="animation-delay:{delay}" clip-path="url(#clip{i})"/>
  </g>""")
    css = (".pulse{animation:pulse 3.2s ease-in-out infinite}"
           "@keyframes pulse{0%,100%{stroke-opacity:.3}50%{stroke-opacity:.95}}"
           ".sweep{animation:sweep 4.5s ease-in-out infinite}"
           "@keyframes sweep{0%{transform:translateX(0)}55%,100%{transform:translateX(360px)}}")
    return svg(1000, 148, "\n".join(groups), "\n".join(defs), css)


def trophy(data):
    prs = data["prs"]
    pr_repos = {p.get("repository_url", "").split("/repos/")[-1] for p in prs if p.get("repository_url")}
    has_hyde = "HyDE-Project/hyde-gallery" in pr_repos
    items = [
        (data["joined"], "FIRST REPOSITORY", "GitHub journey begins"),
        (f"{data['merged_prs']} MERGED PRs", "OPEN SOURCE", f"across {len(pr_repos)} repositories"),
        ("CHISA THEME", "HYDE GALLERY" if has_hyde else "HYDE THEME",
         "merged into hyde-gallery" if has_hyde else "★ theme for HyDE"),
        (f"{data['followers']} FOLLOWERS", "OBSERVATORY", f"{data['public_repos']} public repos · {data['total_stars']} stars"),
    ]
    xs = [130, 380, 630, 880]
    cols = [C["sky4"], C["cyan"], C["sky3"], C["sky5"]]
    line = f'<line x1="90" y1="80" x2="910" y2="80" stroke="url(#tline)" stroke-width="1.4" stroke-dasharray="4 6" opacity="0.8"/>'
    nodes = "".join(
        f'<circle cx="{x}" cy="80" r="14" fill="{col}" opacity="0.12" class="tw" style="animation-delay:{i * 0.4:.1f}s"/>'
        f'<circle cx="{x}" cy="80" r="6" fill="{col}" class="tw" style="animation-delay:{i * 0.4:.1f}s"/>'
        f'<circle cx="{x}" cy="80" r="2.4" fill="#ffffff"/>'
        for i, (x, col) in enumerate(zip(xs, cols)))
    texts = "".join(
        T(x, 116, title, anchor="middle", size=12, fill=col, weight=700, ls="1.4")
        + T(x, 134, sub, anchor="middle", size=9.5, fill=C["dim"], ls="0.8")
        for x, (title, _lbl, sub), col in zip(xs, items, cols))
    labels = "".join(T(x, 58, lbl, anchor="middle", size=9, fill=C["muted"], ls="2.2") for x, (_t, lbl, _s) in zip(xs, items))
    body = f"""
  <rect width="1000" height="152" rx="14" fill="url(#tbg)" stroke="#1e3a5f" stroke-opacity="0.7"/>
  <text x="26" y="28" class="mono" font-size="11" letter-spacing="2.4" fill="#7dd3fc" font-weight="700">✦ CONSTELLATION ACHIEVEMENTS</text>
  <text x="974" y="28" text-anchor="end" class="mono" font-size="9.5" letter-spacing="1.4" fill="#64748b">FRZ013 OBSERVATORY · AUTO-SYNCED</text>
  {line}{nodes}{labels}{texts}"""
    defs = """
    <linearGradient id="tbg" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#0c1424"/><stop offset="100%" stop-color="#060910"/></linearGradient>
    <linearGradient id="tline" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#22d3ee" stop-opacity="0.2"/><stop offset="50%" stop-color="#7dd3fc" stop-opacity="0.9"/><stop offset="100%" stop-color="#0ea5e9" stop-opacity="0.2"/></linearGradient>"""
    return svg(1000, 152, body, defs)


MORE_WORKS = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 64" width="1000" height="64">
  <defs>
    <linearGradient id="mw-bg" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#0c1424"/><stop offset="100%" stop-color="#060910"/></linearGradient>
    <linearGradient id="mw-line" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#22d3ee"/><stop offset="100%" stop-color="#0ea5e9" stop-opacity="0.1"/></linearGradient>
    <style>
      .mw1 { font-family:'JetBrains Mono','SF Mono',Menlo,Consolas,monospace; font-size:12px; letter-spacing:2.4px; fill:#7dd3fc; font-weight:700; }
      .mw2 { font-family:'JetBrains Mono','SF Mono',Menlo,Consolas,monospace; font-size:11px; letter-spacing:1.4px; fill:#94a3b8; }
      .tw { animation: tw 2.8s ease-in-out infinite; }
      @keyframes tw { 0%,100% { opacity:1; } 50% { opacity:.25; } }
    </style>
  </defs>
  <rect x="0.75" y="0.75" width="998.5" height="62.5" rx="13.25" fill="url(#mw-bg)" stroke="#1e3a5f"/>
  <rect x="0" y="0" width="5" height="64" rx="2.5" fill="url(#mw-line)"/>
  <circle cx="34" cy="32" r="3.4" fill="#38bdf8" class="tw"/>
  <text x="50" y="37" class="mw1">MORE ON GITHUB</text>
  <text x="974" y="37" text-anchor="end" class="mw2">github.com/Frz013?tab=repositories ↗</text>
  <path d="M 936 26 L 937.2 30.8 L 942 32 L 937.2 33.2 L 936 38 L 934.8 33.2 L 930 32 L 934.8 30.8 Z" fill="#7dd3fc" class="tw"/>
</svg>
"""


def footer():
    body = f"""
  <rect width="1000" height="118" rx="14" fill="url(#ft-bg)"/>
  <g clip-path="url(#ft-clip)">
    <rect width="1000" height="118" fill="url(#ft-bg)"/>
    <g class="drift1"><path d="M -60 88 Q 160 44 380 78 T 820 74 T 1080 86 L 1080 130 L -60 130 Z" fill="url(#wave1)"/></g>
    <g class="drift2"><path d="M -60 96 Q 220 62 500 92 T 1080 82 L 1080 130 L -60 130 Z" fill="url(#wave2)"/></g>
  </g>
  <g opacity="0.8">
    <path d="M 48 36 L 86 24 L 122 46 L 154 28" fill="none" stroke="#7dd3fc" stroke-opacity="0.55" stroke-width="1.1"/>
    <circle cx="48" cy="36" r="2.2" fill="#7dd3fc" class="tw"/><circle cx="86" cy="24" r="2.6" fill="#ffffff" class="tw" style="animation-delay:0.6s"/>
    <circle cx="122" cy="46" r="2.2" fill="#22d3ee" class="tw" style="animation-delay:1.2s"/><circle cx="154" cy="28" r="2.4" fill="#bae6fd" class="tw" style="animation-delay:0.3s"/>
  </g>
  <g opacity="0.8">
    <path d="M 846 28 L 882 46 L 918 24 L 952 40" fill="none" stroke="#7dd3fc" stroke-opacity="0.55" stroke-width="1.1"/>
    <circle cx="846" cy="28" r="2.2" fill="#bae6fd" class="tw" style="animation-delay:0.5s"/><circle cx="882" cy="46" r="2.4" fill="#22d3ee" class="tw" style="animation-delay:1.1s"/>
    <circle cx="918" cy="24" r="2.8" fill="#ffffff" class="tw" style="animation-delay:0.2s"/><circle cx="952" cy="40" r="2.2" fill="#7dd3fc" class="tw" style="animation-delay:0.9s"/>
  </g>
  <text x="500" y="38" text-anchor="middle" class="mono" font-size="11" letter-spacing="3" fill="#7dd3fc" font-weight="700">✦  α TAURI · ALDEBARAN · TAURUS ♉  ✦</text>
  <text x="500" y="64" text-anchor="middle" class="sans" font-size="13.5" fill="#e0f2fe">Software Engineering Student · Institut Teknologi Sepuluh Nopember</text>
  <text x="500" y="92" text-anchor="middle" class="mono" font-size="9.5" letter-spacing="1.6" fill="#64748b">FEROZ PRASAD PANULUH · SURABAYA, INDONESIA · TAURUS OBSERVATORY</text>
  <rect x="0.5" y="0.5" width="999" height="117" rx="13.5" fill="none" stroke="#1e3a5f"/>"""
    defs = """
    <linearGradient id="ft-bg" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#09090b"/><stop offset="50%" stop-color="#0c1424"/><stop offset="100%" stop-color="#060910"/></linearGradient>
    <linearGradient id="wave1" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#22d3ee" stop-opacity="0.3"/><stop offset="50%" stop-color="#38bdf8" stop-opacity="0.4"/><stop offset="100%" stop-color="#0ea5e9" stop-opacity="0.3"/></linearGradient>
    <linearGradient id="wave2" x1="100%" y1="0%" x2="0%" y2="0%"><stop offset="0%" stop-color="#0ea5e9" stop-opacity="0.2"/><stop offset="50%" stop-color="#7dd3fc" stop-opacity="0.26"/><stop offset="100%" stop-color="#22d3ee" stop-opacity="0.2"/></linearGradient>
    <clipPath id="ft-clip"><rect width="1000" height="118" rx="14"/></clipPath>"""
    css = (".drift1{animation:d1 8s ease-in-out infinite alternate}"
           ".drift2{animation:d2 11s ease-in-out infinite alternate}"
           "@keyframes d1{from{transform:translateX(-28px)}to{transform:translateX(28px)}}"
           "@keyframes d2{from{transform:translateX(32px)}to{transform:translateX(-32px)}}")
    return svg(1000, 118, body, defs, css)
