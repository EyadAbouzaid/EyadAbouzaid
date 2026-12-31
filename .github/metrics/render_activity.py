#!/usr/bin/env python3
"""Render the contributions card used by the profile README.

Writes github-metrics-light.svg and github-metrics-dark.svg at the repository root. Called
by .github/workflows/metrics.yml on a daily schedule, and safe to run by hand:
python3 .github/metrics/render_activity.py

The data comes from the public contribution calendar that GitHub serves for a
user profile, so the workflow needs no personal access token and no secret.
Standard library only.
"""

import re
import urllib.request
from datetime import date, datetime, timedelta
from pathlib import Path

USER = "EyadAbouzaid"
URL = f"https://github.com/users/{USER}/contributions"
UA = "Mozilla/5.0 (compatible; profile-card-renderer/1.0)"

WIDTH = 480
PAD = 12
HEADING = "Contributions"
FONT = ("-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif,"
        "Apple Color Emoji,Segoe UI Emoji")

CELL = 8
GAP = 3
LEFT = 26          # room for the weekday labels
TOP = 18           # room for the month labels
WEEKS = 53

THEMES = {
    "light": {
        "text": "#24292f",
        "muted": "#57606a",
        "heading": "#0366d6",
        "levels": ["#ebedf0", "#9be9a8", "#40c463", "#30a14e", "#216e39"],
    },
    "dark": {
        "text": "#c9d1d9",
        "muted": "#8b949e",
        "heading": "#0366d6",
        "levels": ["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353"],
    },
}

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def fetch() -> str:
    req = urllib.request.Request(URL, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read().decode("utf-8", "replace")


def parse_counts(html: str) -> dict:
    """Return {date: contributions} from the public contribution calendar."""
    counts = {}
    for tag in re.findall(r"<td\b[^>]*>", html):
        m_date = re.search(r'data-date="(\d{4}-\d{2}-\d{2})"', tag)
        m_id = re.search(r'id="([^"]+)"', tag)
        m_level = re.search(r'data-level="(\d+)"', tag)
        if not (m_date and m_id):
            continue
        counts[m_id.group(1)] = {
            "date": datetime.strptime(m_date.group(1), "%Y-%m-%d").date(),
            "level": int(m_level.group(1)) if m_level else 0,
            "value": None,
        }

    for tip in re.findall(r"<tool-tip\b[^>]*>(.*?)</tool-tip>", html, re.S):
        pass  # placeholders replaced below; kept for readability

    for m in re.finditer(r"<tool-tip\b([^>]*)>(.*?)</tool-tip>", html, re.S):
        attrs, text = m.group(1), m.group(2)
        m_for = re.search(r'for="([^"]+)"', attrs)
        if not m_for or m_for.group(1) not in counts:
            continue
        text = re.sub(r"<[^>]+>", "", text).strip()
        if text.lower().startswith("no contributions"):
            counts[m_for.group(1)]["value"] = 0
        else:
            m_n = re.search(r"(\d+)\s+contribution", text)
            if m_n:
                counts[m_for.group(1)]["value"] = int(m_n.group(1))

    out = {}
    for entry in counts.values():
        value = entry["value"] if entry["value"] is not None else (0 if entry["level"] == 0 else 0)
        out[entry["date"]] = (value, entry["level"])
    return out


def streaks(days: dict) -> tuple:
    """Longest run of consecutive days with at least one contribution."""
    best = run = 0
    for day in sorted(days):
        if days[day][0] > 0:
            run += 1
            best = max(best, run)
        else:
            run = 0
    return best


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def render(theme: str, days: dict) -> str:
    t = THEMES[theme]
    total = sum(v for v, _ in days.values())
    best = streaks(days)

    first = min(days)
    # Sunday of the first week
    start = first - timedelta(days=(first.weekday() + 1) % 7)
    weeks = WEEKS

    grid_w = weeks * CELL + (weeks - 1) * GAP
    grid_h = 7 * CELL + 6 * GAP
    width = max(WIDTH, PAD + LEFT + grid_w + PAD)
    heading_y = PAD + 13
    summary_y = heading_y + 18
    grid_y = summary_y + 14
    height = grid_y + TOP + grid_h + PAD + 4

    out = []
    out.append(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" '
        f'height="{height}" viewBox="0 0 {width} {height}" role="img" '
        f'aria-label="{esc(HEADING)}">'
    )
    out.append(f"  <title>{esc(HEADING)}</title>")
    out.append(
        f'  <text x="{PAD}" y="{heading_y}" font-family="{FONT}" font-size="16" '
        f'font-weight="600" fill="{t["heading"]}">{esc(HEADING)}</text>'
    )
    # Counted from the public calendar, which is what a visitor sees; the
    # owner's own view also counts private work, so the label says public.
    summary = f"{total} public contributions in the last 12 months"
    if best:
        summary += f" · longest streak {best} days"
    out.append(
        f'  <text x="{PAD}" y="{summary_y}" font-family="{FONT}" font-size="12" '
        f'fill="{t["muted"]}">{esc(summary)}</text>'
    )

    x0 = PAD + LEFT
    y0 = grid_y + TOP

    # month labels above the week whose midweek day opens a new month
    previous = None
    previous_week = -99
    for i in range(weeks):
        midweek = start + timedelta(days=7 * i + 3)
        if i == 0:
            continue  # the window opens mid-month; start labelling from week 1
        if midweek.month != previous and i - previous_week >= 3:
            previous = midweek.month
            previous_week = i
            lx = x0 + i * (CELL + GAP)
            out.append(
                f'  <text x="{lx}" y="{grid_y + 12}" font-family="{FONT}" '
                f'font-size="10" fill="{t["muted"]}">{MONTHS[midweek.month - 1]}</text>'
            )

    # weekday labels
    for row, name in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        ly = y0 + row * (CELL + GAP) + CELL - 1
        out.append(
            f'  <text x="{PAD}" y="{ly}" font-family="{FONT}" font-size="10" '
            f'fill="{t["muted"]}">{name}</text>'
        )

    for i in range(weeks):
        for row in range(7):
            day = start + timedelta(days=7 * i + row)
            value, level = days.get(day, (0, 0))
            level = max(0, min(4, level))
            x = x0 + i * (CELL + GAP)
            y = y0 + row * (CELL + GAP)
            if day in days:
                when = day.strftime("%B %-d")
                label = (f"{value} contribution{'s' if value != 1 else ''} on {when}"
                         if value else f"No contributions on {when}")
            else:
                label = ""
            out.append(
                f'  <rect x="{x}" y="{y}" width="{CELL}" height="{CELL}" rx="2" '
                f'fill="{t["levels"][level]}">'
                + (f"<title>{esc(label)}</title>" if label else "")
                + "</rect>"
            )

    out.append("</svg>")
    return "\n".join(out) + "\n"


def main():
    days = parse_counts(fetch())
    if not days:
        raise SystemExit("no contribution days parsed; the page layout changed")
    root = Path(__file__).resolve().parents[2]
    for theme in THEMES:
        path = root / f"github-metrics-{theme}.svg"
        path.write_text(render(theme, days), encoding="utf-8")
        print(f"wrote {path.name} ({len(days)} days)")


if __name__ == "__main__":
    main()
