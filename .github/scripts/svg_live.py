#!/usr/bin/env python3
"""Live-data profile SVGs: OSS PRs, telemetry, activity, pulse, 3D terrain, radar."""
import datetime
import math

from profile_core import C, RADAR_AXES, T, esc, star_field, svg


def _short_date(value):
    try:
        d = datetime.datetime.fromisoformat(str(value).replace("Z", "+00:00"))
        return d.strftime("%d %b %Y")
    except ValueError:
        return str(value)[:10]


def card_oss(data):
    groups = {}
    for pr in data["prs"]:
        repo = pr.get("repository_url", "").split("/repos/")[-1] or "unknown"
        groups.setdefault(repo, []).append(pr)
    ordered = sorted(groups.items(), key=lambda kv: (-len(kv[1]), kv[0]))
    height = 92 + sum(34 + 19 * len(items) for _, items in ordered) + 16
    parts = [
        '<rect width="1000" height="%d" rx="14" fill="url(#oss-bg)" stroke="#1e3a5f"/>' % height,
        f'<circle cx="26" cy="31" r="3.4" fill="#38bdf8" class="tw"/>',
        T(38, 35, "OPEN SOURCE CONTRIBUTIONS", size=11, fill=C["sky3"], weight=700, ls=2),
        T(974, 35, f"{data['merged_prs']} MERGED PRs · TAURUS ♉", anchor="end", size=9.5,
          fill=C["dim"], ls=1.4),
        '<line x1="20" y1="50" x2="980" y2="50" stroke="#1e3a5f"/>',
    ]
    y = 78
    for repo, items in ordered:
        parts.append(f'<circle cx="30" cy="{y - 4}" r="3" fill="#22d3ee"/>')
        parts.append(T(42, y, repo, size=12, fill=C["sky4"], weight=700))
        parts.append(T(972, y, f"{len(items)} PR{'s' if len(items) != 1 else ''}", anchor="end",
                       size=10, fill=C["sky3"]))
        y += 22
        for pr in items:
            number = f"#{pr.get('number', '?')}"
            parts.append(T(54, y, number, size=10.5, fill=C["cyan"]))
            title = pr.get("title", "")
            if len(title) > 96:
                title = title[:95] + "…"
            parts.append(T(104, y, title, size=10.5, fill=C["muted"]))
            y += 19
        y += 12
    if not ordered:
        parts.append(T(500, height // 2, "No merged pull requests yet — watch this space.",
                       anchor="middle", size=12, fill=C["muted"]))
    defs = ('<linearGradient id="oss-bg" x1="0%" y1="0%" x2="100%" y2="100%">'
            '<stop offset="0%" stop-color="#0c1424"/><stop offset="100%" stop-color="#060910"/></linearGradient>')
    return svg(1000, height, "\n".join(parts), defs)


def github_telemetry(data):
    langs = sorted(data["languages"].items(), key=lambda kv: -kv[1]) if data["languages"] else [("Python", 1)]
    total = sum(v for _, v in langs) or 1
    top = langs[:5]
    rows = [(k, v / total * 100) for k, v in top]
    other = (sum(v for _, v in langs[5:]) / total * 100) if len(langs) > 5 else 0
    if other >= 1.0:
        rows = rows[:4] + [("Other", other)]
    stats = [(data["public_repos"], "PUBLIC REPOS"), (data["followers"], "FOLLOWERS"),
             (data["following"], "FOLLOWING"), (data["merged_prs"], "MERGED PRs"),
             (data["total_stars"], "TOTAL STARS"), (data["contrib_total"], "CONTRIBUTIONS · 12M")]
    parts = [
        '<rect x="8" y="0" width="452" height="192" rx="14" fill="url(#tl-bg)" stroke="#1e3a5f"/>',
        '<circle cx="26" cy="30" r="3.2" fill="#22d3ee" class="tw"/>',
        T(38, 34, "GITHUB TELEMETRY", size=11, fill=C["sky3"], weight=700, ls=2),
        '<line x1="24" y1="48" x2="444" y2="48" stroke="#1e3a5f"/>',
    ]
    for i, (num, label) in enumerate(stats):
        col, row = i % 2, i // 2
        x = 34 + col * 204
        y = 88 + row * 42
        parts.append(f'<text x="{x}" y="{y}" class="sans" font-size="28" font-weight="800" fill="{C["sky4"]}">{esc(num)}</text>')
        parts.append(T(x + 2, y + 16, label, size=9, fill=C["muted"], ls=1.4))
    parts += [
        '<rect x="472" y="0" width="520" height="192" rx="14" fill="url(#tl-bg)" stroke="#1e3a5f"/>',
        '<circle cx="490" cy="30" r="3.2" fill="#38bdf8" class="tw" style="animation-delay:.6s"/>',
        T(502, 34, "LANGUAGE MATRIX", size=11, fill=C["sky3"], weight=700, ls=2),
        '<line x1="488" y1="48" x2="976" y2="48" stroke="#1e3a5f"/>',
    ]
    ramp = ["#7dd3fc", "#38bdf8", "#0ea5e9", "#22d3ee", "#0284c7"]
    for i, (name, pct) in enumerate(rows):
        y = 74 + i * 22
        parts.append(T(492, y, name[:10], size=10.5, fill=C["pale"], weight=600))
        parts.append(f'<rect x="586" y="{y - 8}" width="310" height="8" rx="4" fill="#0f1d33"/>')
        width = max(3, min(310, 310 * pct / 100))
        parts.append(f'<rect x="586" y="{y - 8}" width="{width:.1f}" height="8" rx="4" fill="{ramp[i % len(ramp)]}"/>')
        parts.append(T(976, y, f"{pct:.1f}%", anchor="end", size=10, fill=C["sky3"]))
    defs = ('<linearGradient id="tl-bg" x1="0%" y1="0%" x2="100%" y2="100%">'
            '<stop offset="0%" stop-color="#0c1424"/><stop offset="100%" stop-color="#060910"/></linearGradient>')
    return svg(1000, 192, "\n".join(parts), defs)


def activity_now(data):
    recent = sorted(data["owned"], key=lambda r: r.get("pushed_at", ""), reverse=True)[:3]
    parts = [
        '<rect x="8" y="0" width="596" height="150" rx="14" fill="url(#an-bg)" stroke="#1e3a5f"/>',
        '<circle cx="26" cy="30" r="3.2" fill="#38bdf8" class="tw"/>',
        T(38, 34, "RECENT PUSHES", size=11, fill=C["sky3"], weight=700, ls=2),
        '<line x1="24" y1="46" x2="588" y2="46" stroke="#1e3a5f"/>',
    ]
    for i, repo in enumerate(recent):
        y = 72 + i * 24
        desc = repo.get("description") or "No description"
        if len(desc) > 44:
            desc = desc[:43] + "…"
        parts.append(f'<circle cx="32" cy="{y - 4}" r="2.6" fill="#22d3ee"/>')
        parts.append(T(44, y, repo.get("name", ""), size=11.5, fill=C["sky4"], weight=600))
        parts.append(T(190, y, desc, size=10, fill=C["muted"]))
        parts.append(T(588, y, _short_date(repo.get("pushed_at", "")), anchor="end", size=9.5, fill=C["dim"]))
    if not recent:
        parts.append(T(300, 96, "No public push data available right now.", anchor="middle", size=11, fill=C["muted"]))
    now_rows = [("Focus", "Python CLI tools · Discord bots"),
                ("Learning", "Python · JavaScript · C"),
                ("Setup", "Linux · Vim · Git"),
                ("Vibe", "Coffee ☕ · Lo-fi playlists")]
    parts += [
        '<rect x="616" y="0" width="376" height="150" rx="14" fill="url(#an-bg)" stroke="#1e3a5f"/>',
        '<circle cx="634" cy="30" r="3.2" fill="#22d3ee" class="tw" style="animation-delay:.7s"/>',
        T(646, 34, "NOW", size=11, fill=C["sky3"], weight=700, ls=2),
        '<line x1="632" y1="46" x2="976" y2="46" stroke="#1e3a5f"/>',
    ]
    for i, (key, value) in enumerate(now_rows):
        y = 72 + i * 21
        parts.append(T(636, y, key, size=10.5, fill=C["sky3"], weight=600))
        val = value
        if len(val) > 35:
            val = val[:34] + "…"
        parts.append(T(712, y, val, size=10.5, fill=C["pale"]))
    defs = ('<linearGradient id="an-bg" x1="0%" y1="0%" x2="100%" y2="100%">'
            '<stop offset="0%" stop-color="#0c1424"/><stop offset="100%" stop-color="#060910"/></linearGradient>')
    return svg(1000, 150, "\n".join(parts), defs)


PULSE_COLORS = ["#0e1a2e", "#075985", "#0284c7", "#38bdf8", "#7dd3fc"]


def _pulse_level(count):
    if count >= 10:
        return 4
    if count >= 6:
        return 3
    if count >= 3:
        return 2
    return 1


def contribution_pulse(data):
    days = data["contributions"]
    active = sum(1 for d in days if d["count"] > 0)
    parts = [
        '<rect width="1000" height="190" rx="14" fill="url(#cp-bg)" stroke="#1e3a5f"/>',
        '<circle cx="26" cy="31" r="3.4" fill="#22d3ee" class="tw"/>',
        T(38, 35, "CONTRIBUTION PULSE · LAST 12 MONTHS", size=11, fill=C["sky3"], weight=700, ls=2),
        T(974, 35, f"{data['contrib_total']} contributions · {active} active days", anchor="end",
          size=10, fill=C["muted"]),
    ]
    if days:
        first = days[0]["date"]
        for d in days:
            col = min(52, (d["date"] - first).days // 7)
            row = (d["date"].weekday() + 1) % 7
            x = 28 + col * 16
            y = 58 + row * 16
            level = _pulse_level(d["count"]) if d["count"] > 0 else 0
            parts.append(f'<rect x="{x}" y="{y}" width="13" height="13" rx="3" fill="{PULSE_COLORS[level]}"/>')
    else:
        parts.append(T(500, 115, "Contribution calendar unavailable right now.", anchor="middle",
                       size=12, fill=C["muted"]))
    parts.append(T(30, 182, "less", size=9, fill=C["dim"]))
    for i, color in enumerate(PULSE_COLORS):
        parts.append(f'<rect x="{58 + i * 17}" y="172" width="12" height="12" rx="3" fill="{color}"/>')
    parts.append(T(58 + 5 * 17 + 4, 182, "more", size=9, fill=C["dim"]))
    defs = ('<linearGradient id="cp-bg" x1="0%" y1="0%" x2="100%" y2="100%">'
            '<stop offset="0%" stop-color="#0c1424"/><stop offset="100%" stop-color="#060910"/></linearGradient>')
    return svg(1000, 190, "\n".join(parts), defs)


def contrib_3d(data):
    days = data["contributions"]
    grid = [[0] * 7 for _ in range(53)]
    if days:
        first = days[0]["date"]
        for d in days:
            col = min(52, (d["date"] - first).days // 7)
            row = (d["date"].weekday() + 1) % 7
            grid[col][row] = d["count"]
    top_cols = ["#0e1a2e", "#0b5f8a", "#0284c7", "#38bdf8", "#7dd3fc"]
    left_cols = ["#0e1a2e", "#08476b", "#0369a1", "#0ea5e9", "#38bdf8"]
    right_cols = ["#0e1a2e", "#062f47", "#054a75", "#0284c7", "#0ea5e9"]
    hw, hh = 6.2, 3.1
    x0, y0 = 118, 152
    parts = []
    for c in range(53):
        for r in range(7):
            count = grid[c][r]
            sx = x0 + c * 15.2 - r * 4.2
            sy = y0 + c * 3.2 + r * 6.4
            if count <= 0:
                pts = f"{sx:.1f},{sy - hh:.1f} {sx + hw:.1f},{sy:.1f} {sx:.1f},{sy + hh:.1f} {sx - hw:.1f},{sy:.1f}"
                parts.append(f'<polygon points="{pts}" fill="{top_cols[0]}"/>')
                continue
            lvl = _pulse_level(count)
            h = 6 + min(30, count * 3.0)
            top_y = sy - h
            top_pts = f"{sx:.1f},{top_y - hh:.1f} {sx + hw:.1f},{top_y:.1f} {sx:.1f},{top_y + hh:.1f} {sx - hw:.1f},{top_y:.1f}"
            left_pts = f"{sx - hw:.1f},{top_y:.1f} {sx:.1f},{top_y + hh:.1f} {sx:.1f},{sy + hh:.1f} {sx - hw:.1f},{sy:.1f}"
            right_pts = f"{sx + hw:.1f},{top_y:.1f} {sx:.1f},{top_y + hh:.1f} {sx:.1f},{sy + hh:.1f} {sx + hw:.1f},{sy:.1f}"
            parts.append(f'<polygon points="{left_pts}" fill="{left_cols[lvl]}"/>')
            parts.append(f'<polygon points="{right_pts}" fill="{right_cols[lvl]}"/>')
            parts.append(f'<polygon points="{top_pts}" fill="{top_cols[lvl]}"/>')
    head = [
        '<rect width="1000" height="380" rx="14" fill="url(#c3-bg)" stroke="#1e3a5f"/>',
        f'<g>{star_field(29, 70, 1000, 380)}</g>',
        '<circle cx="26" cy="31" r="3.4" fill="#38bdf8" class="tw"/>',
        T(38, 35, "3D CONTRIBUTION TERRAIN · CONSTELLATION GRID", size=11, fill=C["sky3"], weight=700, ls=2),
        T(974, 35, f"{data['contrib_total']} contributions · TAURUS ♉", anchor="end", size=10,
          fill=C["muted"], ls=1),
    ]
    defs = ('<linearGradient id="c3-bg" x1="0%" y1="0%" x2="100%" y2="100%">'
            '<stop offset="0%" stop-color="#0c1424"/><stop offset="100%" stop-color="#060910"/></linearGradient>')
    return svg(1000, 380, "\n".join(head + parts), defs)


def skill_radar(data):
    # Left panel: capability radar
    cx, cy, radius = 250, 174, 82
    pts = []
    for i, (_label, value) in enumerate(RADAR_AXES):
        ang = math.radians(-90 + i * 60)
        rr = radius * value / 100
        pts.append((cx + math.cos(ang) * rr, cy + math.sin(ang) * rr))
    poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    rings = "".join(
        f'<circle r="{r}" fill="none" stroke="{"#1e3a5f" if r == radius else "#16283f"}" '
        f'stroke-width="1"{" stroke-dasharray=\"3 5\"" if r == radius else ""}/>'
        for r in (radius, 62, 42, 21))
    spokes = "".join(
        f'<line x1="0" y1="0" x2="{math.cos(math.radians(-90 + i * 60)) * radius:.1f}" '
        f'y2="{math.sin(math.radians(-90 + i * 60)) * radius:.1f}" stroke="#1e3a5f" stroke-width="0.9"/>'
        for i in range(6))
    labels = []
    node_cols = ["#ffffff", "#38bdf8", "#22d3ee", "#7dd3fc", "#bae6fd", "#38bdf8"]
    nodes = []
    for i, (label, _value) in enumerate(RADAR_AXES):
        ang = math.radians(-90 + i * 60)
        lx = cx + math.cos(ang) * (radius + 16)
        ly = cy + math.sin(ang) * (radius + 16) + 3
        anchor = "start" if math.cos(ang) > 0.3 else ("end" if math.cos(ang) < -0.3 else "middle")
        labels.append(T(round(lx, 1), round(ly, 1), label, anchor=anchor, size=9.5,
                        fill=C["pale"], weight=600, ls="0.8"))
        x, y = pts[i]
        nodes.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.6" fill="{node_cols[i]}" opacity="0.18"/>'
                     f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.2" fill="{node_cols[i]}" class="tw" '
                     f'style="animation-delay:{i * 0.3:.1f}s"/>')
    left = [
        '<rect x="8" y="0" width="484" height="290" rx="14" fill="url(#rd-bg)" stroke="#1e3a5f"/>',
        '<circle cx="26" cy="30" r="3.4" fill="#38bdf8" class="tw"/>',
        T(38, 34, "CAPABILITY RADAR · TAURUS ♉", size=11, fill=C["sky3"], weight=700, ls=2),
        '<line x1="22" y1="48" x2="478" y2="48" stroke="#1e3a5f"/>',
        f'<g transform="translate({cx}, {cy})">{rings}{spokes}</g>',
        '<g class="r-spin">'
        f'<path d="M {cx} {cy} L {cx} {cy - radius} A {radius} {radius} 0 0 1 {cx + radius * 0.64:.1f} {cy - radius * 0.77:.1f} Z" fill="url(#sweep-grad)"/>'
        f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - radius}" stroke="#7dd3fc" stroke-opacity="0.7" stroke-width="1.3"/></g>',
        f'<polygon points="{poly}" fill="url(#radar-fill)" stroke="#7dd3fc" stroke-width="1.8"/>',
        "".join(nodes), "".join(labels),
    ]
    # Right panel: milestones from live data
    prs = data["prs"]
    pr_repos = {p.get("repository_url", "").split("/repos/")[-1] for p in prs if p.get("repository_url")}
    has_hyde = "HyDE-Project/hyde-gallery" in pr_repos
    milestones = [
        (f"First GitHub repository · {data['joined']}", "The Taurus observatory opens"),
        (f"{data['public_repos']} public repositories · {data['total_stars']} stars",
         "Chisa theme leads the constellation"),
        (f"{data['merged_prs']} merged pull requests · {len(pr_repos)} repositories",
         "Including Langit Kita team project" if len(pr_repos) > 1 else "Open source contributions"),
        ("Chisa theme merged into HyDE gallery" if has_hyde else "Chisa · HyDE theme for Wuthering Waves",
         "pull request #110 · HyDE-Project/hyde-gallery" if has_hyde else "Theme with Tokyo Night calm"),
        (f"{data['followers']} followers · {data['contrib_total']} contributions this year",
         "Taurus ♉ · Surabaya, Indonesia"),
    ]
    node_cols2 = ["#38bdf8", "#22d3ee", "#0ea5e9", "#7dd3fc", "#0284c7"]
    right = [
        '<rect x="508" y="0" width="484" height="290" rx="14" fill="url(#rd-bg)" stroke="#1e3a5f"/>',
        '<circle cx="528" cy="30" r="3.4" fill="#22d3ee" class="tw" style="animation-delay:.5s"/>',
        T(540, 34, "CONSTELLATION MILESTONES", size=11, fill=C["sky3"], weight=700, ls=2),
        '<line x1="522" y1="48" x2="978" y2="48" stroke="#1e3a5f"/>',
        '<line x1="552" y1="74" x2="552" y2="254" stroke="url(#rail-grad)" stroke-width="2" stroke-opacity="0.55"/>',
        '<line x1="552" y1="74" x2="552" y2="254" stroke="#ffffff" stroke-width="2.4" class="rflow"/>',
    ]
    for i, (title, sub) in enumerate(milestones):
        y = 78 + i * 44
        right.append(f'<circle cx="552" cy="{y}" r="5" fill="{node_cols2[i]}" class="tw" style="animation-delay:{i * 0.4:.1f}s"/>'
                     f'<circle cx="552" cy="{y}" r="2.2" fill="#ffffff"/>')
        if len(title) > 46:
            title = title[:45] + "…"
        right.append(T(572, y - 2, title, cls="sans", size=12.5, fill=C["pale"], weight=600))
        right.append(T(572, y + 13, sub, size=10, fill=C["muted"]))
    defs = """
    <linearGradient id="rd-bg" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#0c1424"/><stop offset="100%" stop-color="#060910"/></linearGradient>
    <linearGradient id="radar-fill" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#38bdf8" stop-opacity="0.45"/><stop offset="55%" stop-color="#0284c7" stop-opacity="0.32"/><stop offset="100%" stop-color="#22d3ee" stop-opacity="0.38"/></linearGradient>
    <linearGradient id="sweep-grad" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#7dd3fc" stop-opacity="0.32"/><stop offset="100%" stop-color="#0ea5e9" stop-opacity="0"/></linearGradient>
    <linearGradient id="rail-grad" x1="0%" y1="0%" x2="0%" y2="100%"><stop offset="0%" stop-color="#22d3ee"/><stop offset="50%" stop-color="#38bdf8"/><stop offset="100%" stop-color="#7dd3fc"/></linearGradient>"""
    css = (".r-spin{transform-origin:250px 174px;animation:rsp 7s linear infinite}"
           "@keyframes rsp{from{transform:rotate(0deg)}to{transform:rotate(360deg)}}"
           ".rflow{stroke-dasharray:26 200;stroke-dashoffset:226;animation:rf 3.8s ease-in-out infinite}"
           "@keyframes rf{0%{stroke-dashoffset:226;opacity:0}15%{opacity:1}85%{opacity:1}100%{stroke-dashoffset:-26;opacity:0}}")
    return svg(1000, 290, "\n".join(left + right), defs, css)
