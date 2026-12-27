#!/usr/bin/env python3
"""Generate all Taurus-observatory profile SVGs from live GitHub data.

Run locally:  python .github/scripts/update_activity.py
In Actions:   .github/workflows/update-activity.yml runs every 6 hours.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from profile_core import collect  # noqa: E402
import svg_cards  # noqa: E402
import svg_live  # noqa: E402
import svg_more  # noqa: E402
import svg_static  # noqa: E402

ROOT = HERE.parents[1]
ASSETS = ROOT / "assets"


def main():
    ASSETS.mkdir(parents=True, exist_ok=True)
    data = collect()
    outputs = {
        "banner.svg": svg_static.banner(),
        "telemetry-bar.svg": svg_static.telemetry_bar(),
        "divider.svg": svg_static.DIVIDER,
        "hero-stats.svg": svg_static.hero_stats(data),
        "trophy-constellation.svg": svg_static.trophy(data),
        "taurus-footer.svg": svg_static.footer(),
        "more-works.svg": svg_static.MORE_WORKS,
        "terminal.svg": svg_more.terminal(),
        "skill-icons-animated.svg": svg_more.skill_icons(),
        "stack-matrix.svg": svg_more.stack_matrix(),
        "oss-contributions.svg": svg_live.card_oss(data),
        "github-telemetry.svg": svg_live.github_telemetry(data),
        "activity-now.svg": svg_live.activity_now(data),
        "contribution-pulse.svg": svg_live.contribution_pulse(data),
        "contrib-3d-constellation.svg": svg_live.contrib_3d(data),
        "skill-radar.svg": svg_live.skill_radar(data),
    }
    outputs.update(svg_cards.cards(data))
    for name, content in outputs.items():
        (ASSETS / name).write_text(content, encoding="utf-8")
    print(f"wrote {len(outputs)} SVGs to {ASSETS}")
    print(f"merged_prs={data['merged_prs']} repos={data['public_repos']} "
          f"stars={data['total_stars']} followers={data['followers']} "
          f"contributions={data['contrib_total']} languages={len(data['languages'])}")


if __name__ == "__main__":
    main()
