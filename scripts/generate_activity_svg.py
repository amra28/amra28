#!/usr/bin/env python3
"""
Generates a custom 12-month LED Contribution Matrix + Weekly Velocity Sparkline SVG
matching Amirhosein Rabei's dark architecture blueprint theme.
Zero third-party dependencies (Python 3 stdlib only).
"""

import datetime as dt
import html
import json
import os
import sys
import urllib.error
import urllib.request


GRAPHQL_QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            contributionCount
            date
          }
        }
      }
    }
  }
}
"""


def fetch_calendar(username: str, token: str):
    if not token or not username:
        return None
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": GRAPHQL_QUERY, "variables": {"login": username}}).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "Amirhosein-Profile-LED-Generator",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
        return (
            payload.get("data", {})
            .get("user", {})
            .get("contributionsCollection", {})
            .get("contributionCalendar")
        )
    except Exception as exc:
        print(f"[warn] GraphQL fetch failed ({exc}); falling back to synthetic preview.", file=sys.stderr)
        return None


def synthetic_calendar():
    today = dt.date.today()
    start = today - dt.timedelta(days=52 * 7 - 1)
    weeks = []
    pattern = [0, 2, 4, 1, 6, 3, 0, 5, 8, 2, 3, 11, 4, 1, 0, 3, 7, 5, 2, 9]
    total = 0
    idx = 0
    for w in range(52):
        days = []
        for d in range(7):
            cur = start + dt.timedelta(days=w * 7 + d)
            val = pattern[(idx + w * 3 + d * 2) % len(pattern)]
            if d in (5, 6) and val > 4:
                val = val // 2
            total += val
            days.append({"contributionCount": val, "date": cur.isoformat()})
            idx += 1
        weeks.append({"contributionDays": days})
    return {"totalContributions": total, "weeks": weeks}


def pick_led_color(count: int, max_day: int) -> str:
    if count <= 0:
        return "#151B2B"
    if max_day <= 1:
        return "#00E5FF"
    ratio = count / max_day
    if ratio < 0.25:
        return "#0E4F63"
    if ratio < 0.50:
        return "#0299BA"
    if ratio < 0.78:
        return "#00E5FF"
    return "#FFD000"


def compute_stats(weeks):
    flat = [day for w in weeks for day in w.get("contributionDays", [])]
    longest = 0
    current = 0
    busiest = 0
    for day in flat:
        c = int(day.get("contributionCount", 0))
        if c > busiest:
            busiest = c
        if c > 0:
            current += 1
            if current > longest:
                longest = current
        else:
            current = 0
    weekly_totals = [
        sum(int(d.get("contributionCount", 0)) for d in w.get("contributionDays", []))
        for w in weeks
    ]
    return longest, busiest, weekly_totals


def render_svg(calendar: dict, username: str) -> str:
    weeks = calendar.get("weeks", [])[-52:]
    total = int(calendar.get("totalContributions", 0))
    longest, busiest, weekly = compute_stats(weeks)
    updated = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d UTC")

    cells = []
    start_x = 32
    start_y = 74
    step = 10.6
    for col, week in enumerate(weeks):
        for row, day in enumerate(week.get("contributionDays", [])[:7]):
            cnt = int(day.get("contributionCount", 0))
            color = pick_led_color(cnt, max(busiest, 4))
            cx = start_x + col * step
            cy = start_y + row * 12.5
            cells.append(
                f'<rect x="{cx:.1f}" y="{cy:.1f}" width="7.8" height="7.8" rx="2.2" fill="{color}"/>'
            )

    # Sparkline box on the right: x=614..888, y=72..156
    sp_x0, sp_w = 620.0, 260.0
    sp_y0, sp_h = 82.0, 68.0
    max_w = max(weekly) if weekly and max(weekly) > 0 else 1
    pts = []
    for i, val in enumerate(weekly):
        px = sp_x0 + (i / max(len(weekly) - 1, 1)) * sp_w
        py = sp_y0 + sp_h - (val / max_w) * sp_h
        pts.append((px, py))

    poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    area = (
        f"M {sp_x0:.1f} {sp_y0 + sp_h:.1f} "
        + " ".join(f"L {x:.1f} {y:.1f}" for x, y in pts)
        + f" L {sp_x0 + sp_w:.1f} {sp_y0 + sp_h:.1f} Z"
    )
    last_x, last_y = pts[-1] if pts else (sp_x0 + sp_w, sp_y0 + sp_h)
    safe_user = html.escape(username or "amirhosein")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 206" width="920" height="206" role="img" aria-label="12-month GitHub activity LED panel: {total} contributions, longest streak {longest} days, busiest day {busiest}">
  <title>Activity LED Telemetry — {safe_user}</title>
  <defs>
    <style>
      .sans {{ font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif; }}
      .mono {{ font-family: 'Cascadia Code', 'JetBrains Mono', 'Fira Code', Consolas, monospace; }}
    </style>
    <linearGradient id="sparkFill" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#00E5FF" stop-opacity="0.32"/>
      <stop offset="100%" stop-color="#00E5FF" stop-opacity="0.0"/>
    </linearGradient>
    <pattern id="ledGrid" width="20" height="20" patternUnits="userSpaceOnUse">
      <circle cx="10" cy="10" r="1" fill="#1C2335"/>
    </pattern>
  </defs>

  <rect x="2" y="2" width="916" height="202" rx="16" fill="#0B0D13" stroke="#1E2638" stroke-width="1.5"/>
  <rect x="3" y="3" width="914" height="200" rx="15" fill="url(#ledGrid)"/>

  <text x="30" y="35" class="sans" font-size="19" font-weight="800" fill="#F8FAFC">Contribution Telemetry</text>
  <text x="256" y="34" class="mono" font-size="11.2" fill="#38BDF8">{total} contributions</text>
  <text x="382" y="34" class="mono" font-size="11.2" fill="#94A3B8">· longest streak {longest}d · peak day {busiest}</text>
  <text x="738" y="34" class="mono" font-size="10.2" fill="#64748B">synced {updated}</text>

  <!-- 52 x 7 LED Matrix -->
  <rect x="22" y="54" width="574" height="122" rx="11" fill="#0F131E" stroke="#222B40"/>
  {"".join(cells)}

  <!-- Legend -->
  <text x="32" y="191" class="mono" font-size="9.8" fill="#64748B">12-month daily LED matrix (auto-updated via GitHub Actions)</text>
  <g transform="translate(454, 182)">
    <text x="0" y="9" class="mono" font-size="9.5" fill="#64748B">idle</text>
    <rect x="28" y="1" width="8" height="8" rx="2" fill="#151B2B"/>
    <rect x="40" y="1" width="8" height="8" rx="2" fill="#0E4F63"/>
    <rect x="52" y="1" width="8" height="8" rx="2" fill="#0299BA"/>
    <rect x="64" y="1" width="8" height="8" rx="2" fill="#00E5FF"/>
    <rect x="76" y="1" width="8" height="8" rx="2" fill="#FFD000"/>
    <text x="90" y="9" class="mono" font-size="9.5" fill="#FBBF24">peak</text>
  </g>

  <!-- Weekly Sparkline Panel -->
  <rect x="608" y="54" width="286" height="122" rx="11" fill="#0F131E" stroke="#222B40"/>
  <text x="622" y="73" class="mono" font-size="10" font-weight="600" fill="#94A3B8">weekly velocity · 52w trend</text>
  <path d="{area}" fill="url(#sparkFill)"/>
  <polyline points="{poly}" fill="none" stroke="#00E5FF" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="{last_x:.1f}" cy="{last_y:.1f}" r="3.8" fill="#FFD000"/>
  <text x="622" y="166" class="mono" font-size="9.5" fill="#64748B">peak week: {max_w} commits · branch: output</text>
</svg>
"""


def main():
    out_path = sys.argv[1] if len(sys.argv) > 1 else "assets/activity-led.svg"
    username = os.environ.get("GITHUB_REPOSITORY_OWNER", "").strip()
    token = (
        os.environ.get("METRICS_TOKEN", "").strip()
        or os.environ.get("GITHUB_TOKEN", "").strip()
    )
    cal = fetch_calendar(username, token) or synthetic_calendar()
    svg = render_svg(cal, username or "Amirhosein Rabei")
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(svg)
    print(f"Generated {out_path} ({len(svg)} bytes)")


if __name__ == "__main__":
    main()
