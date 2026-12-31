"""Render the current week and the previous 11 weeks from GitHub's calendar."""
from collections import Counter
from datetime import date, timedelta
import json
from pathlib import Path
import subprocess

QUERY = """
query {
  user(login: "ingibanezcarrasco") {
    contributionsCollection {
      contributionCalendar {
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}
"""
LABELS = {
    "es": ("contribuciones", "días activos", "Ene Feb Mar Abr May Jun Jul Ago Sep Oct Nov Dic"),
    "en": ("contributions", "active days", "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec"),
}


def weekly(weeks):
    days = {}
    for week in weeks:
        for entry in week["contributionDays"]:
            day = date.fromisoformat(entry["date"])
            value = entry["contributionCount"]
            if type(value) is not int or value < 0 or day in days:
                raise ValueError("Invalid contribution calendar")
            days[day] = value
    end = max(days)
    first = end - timedelta(days=77 + end.weekday())
    if sum(first <= d <= end for d in days) != (end - first).days + 1:
        raise ValueError("Incomplete contribution calendar")
    counts = Counter()
    active = 0
    for day, n in sorted(days.items()):
        if day >= first:
            counts[day - timedelta(days=day.weekday())] += n
            active += n > 0
    return first, end, counts, active


def render(data, lang):
    first, end, counts, active = data
    contributions, days, names = LABELS[lang]
    names = names.split()
    total = sum(counts.values())
    peak = max(1, max(counts.values()))
    period = f"{first:%d} {names[first.month-1]} – {end:%d} {names[end.month-1]} {end.year}"
    summary = f"{total} {contributions} · {active} {days}"
    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="760" height="250" viewBox="0 0 760 250" role="img" aria-labelledby="title">',
        f'  <title id="title">{summary} · {period}</title>',
        '  <rect width="760" height="250" rx="16" fill="#0d1c2a"/>',
        '  <g font-family="Arial, sans-serif" font-size="22" fill="#b3c8dc">',
        f'    <text x="24" y="40" font-weight="bold" fill="#f1f7ff">{summary}</text>',
        f'    <text x="736" y="40" text-anchor="end">{period}</text>',
        '    <path d="M24 186H736" stroke="#385167" stroke-width="2"/>',
        '    <g text-anchor="middle">',
    ]
    for i, (monday, n) in enumerate(counts.items()):
        x = 50 + 60 * i
        height = max(4, round(96 * n / peak)) if n else 0
        color = "#37decd" if n == peak else "#67b1e1"
        svg += [
            f'      <rect x="{x-17}" y="{186-height}" width="34" height="{height}" rx="4" fill="{color}"/>',
            f'      <text x="{x}" y="{176-height}" fill="#f1f7ff">{n}</text>',
            f'      <text x="{x}" y="212">{monday:%d}</text>',
            f'      <text x="{x}" y="234" font-size="19">{names[monday.month-1]}</text>',
        ]
    return "\n".join(svg + ["    </g>", "  </g>", "</svg>", ""])


if __name__ == "__main__":
    output = subprocess.check_output(["gh", "api", "graphql", "-f", "query=" + QUERY])
    calendar = json.loads(output)["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    data = weekly(calendar["weeks"])
    for lang in LABELS:
        Path(f"assets/activity-{lang}.svg").write_text(render(data, lang), encoding="utf-8")
