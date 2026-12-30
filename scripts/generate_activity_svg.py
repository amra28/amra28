#!/usr/bin/env python3
"""
Generates the 12-month Spatial Aurora Contribution Radar + Weekly Velocity Waveform SVG
for Amirhosein Rabei's GitHub Profile (Python 3 stdlib only).
"""

import datetime as dt
import html
import json
import os
import sys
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
            "User-Agent": "Amara-Spatial-Radar/10.4",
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
        print(f"[warn] GraphQL fetch failed ({exc}); using synthetic radar.", file=sys.stderr)
        return None


def synthetic_calendar():
    today = dt.date.today()
    start = today - dt.timedelta(days=52 * 7 - 1)
    pattern = [0, 2, 4, 1, 6, 3, 0, 5, 8, 2, 3, 11, 4, 1, 0, 3, 7, 5, 2, 9]
    weeks, total, idx = [], 0, 0
    for w in range(52):
        days = []
        for d in range(7):
            cur = start + dt.timedelta(days=w * 7 + d)
            val = pattern[(idx + w * 3 + d * 2) % len(pattern)]
            if d in (5, 6) and val > 4:
                val //= 2
            total += val
            days.append({"contributionCount": val, "date": cur.isoformat()})
            idx += 1
        weeks.append({"contributionDays": days})
    return {"totalContributions": total, "weeks": weeks}


def pick_color(count: int, max_day: int) -> str:
    if count <= 0:
        return "#101E38"
    if max_day <= 1:
        return "#00F0FF"
    r = count / max_day
    if r < 0.25:
        return "#133E68"
    if r < 0.52:
        return "#1D6FA8"
    if r < 0.80:
        return "#00F0FF"
    return "#34D399"


def render_svg(calendar: dict, username: str) -> str:
    weeks = calendar.get("weeks", [])[-52:]
    total = int(calendar.get("totalContributions", 0))
    flat = [d for w in weeks for d in w.get("contributionDays", [])]
    longest = cur = busiest = 0
    for d in flat:
        c = int(d.get("contributionCount", 0))
        busiest = max(busiest, c)
        cur = cur + 1 if c > 0 else 0
        longest = max(longest, cur)

    weekly = [sum(int(d.get("contributionCount", 0)) for d in w.get("contributionDays", [])) for w in weeks]
    updated = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d UTC")

    cells = []
    for col, week in enumerate(weeks):
        for row, day in enumerate(week.get("contributionDays", [])[:7]):
            cnt = int(day.get("contributionCount", 0))
            fill = pick_color(cnt, max(busiest, 4))
            cx = 32.0 + col * 11.0
            cy = 74.0 + row * 12.5
            cells.append(f'<rect x="{cx:.1f}" y="{cy:.1f}" width="8.0" height="8.0" rx="2.3" fill="{fill}"/>')

    sp_x0, sp_w, sp_y0, sp_h = 636.0, 282.0, 82.0, 68.0
    max_w = max(weekly) if weekly and max(weekly) > 0 else 1
    pts = [
        (sp_x0 + (i / max(len(weekly) - 1, 1)) * sp_w, sp_y0 + sp_h - (v / max_w) * sp_h)
        for i, v in enumerate(weekly)
    ]
    poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    area = f"M {sp_x0:.1f} {sp_y0 + sp_h:.1f} " + " ".join(f"L {x:.1f} {y:.1f}" for x, y in pts) + f" L {sp_x0 + sp_w:.1f} {sp_y0 + sp_h:.1f} Z"
    lx, ly = pts[-1] if pts else (sp_x0 + sp_w, sp_y0 + sp_h)
    safe_user = html.escape(username or "amirhosein")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 206" width="960" height="206" role="img" aria-label="12-Month Spatial Aurora Contribution Radar: {total} contributions">
  <title>Spatial Contribution Radar — {safe_user}</title>
  <defs>
    <style>
      .sans {{ font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif; }}
      .mono {{ font-family: 'Cascadia Code', 'JetBrains Mono', 'Fira Code', Consolas, monospace; }}
    </style>
    <linearGradient id="auroraSpark" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#00F0FF" stop-opacity="0.34"/>
      <stop offset="100%" stop-color="#818CF8" stop-opacity="0.0"/>
    </linearGradient>
  </defs>
  <rect x="2" y="2" width="956" height="202" rx="16" fill="#070F20" stroke="#1E3B68" stroke-width="1.4"/>
  <text x="28" y="34" class="sans" font-size="18.5" font-weight="800" fill="#F8FAFC">Spatial Contribution Radar</text>
  <text x="282" y="33" class="mono" font-size="10.8" fill="#00F0FF">{total} contributions</text>
  <text x="412" y="33" class="mono" font-size="10.8" fill="#7FA1C9">· streak {longest}d · peak day {busiest}</text>
  <text x="772" y="33" class="mono" font-size="10" fill="#64748B">synced {updated}</text>

  <rect x="22" y="52" width="594" height="124" rx="11" fill="#050B18" stroke="#19325A"/>
  {"".join(cells)}

  <text x="30" y="191" class="mono" font-size="9.5" fill="#64748B">daily commit density matrix · zero main-branch commit noise</text>
  <g transform="translate(470, 182)">
    <text x="0" y="9" class="mono" font-size="9.5" fill="#64748B">low</text>
    <rect x="26" y="1" width="8" height="8" rx="2" fill="#101E38"/>
    <rect x="38" y="1" width="8" height="8" rx="2" fill="#133E68"/>
    <rect x="50" y="1" width="8" height="8" rx="2" fill="#1D6FA8"/>
    <rect x="62" y="1" width="8" height="8" rx="2" fill="#00F0FF"/>
    <rect x="74" y="1" width="8" height="8" rx="2" fill="#34D399"/>
    <text x="88" y="9" class="mono" font-size="9.5" fill="#34D399">peak</text>
  </g>

  <rect x="626" y="52" width="310" height="124" rx="11" fill="#050B18" stroke="#19325A"/>
  <text x="640" y="72" class="mono" font-size="10" font-weight="700" fill="#8AA8D0">WEEKLY VELOCITY WAVEFORM</text>
  <path d="{area}" fill="url(#auroraSpark)"/>
  <polyline points="{poly}" fill="none" stroke="#00F0FF" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="{lx:.1f}" cy="{ly:.1f}" r="4" fill="#34D399"/>
  <text x="640" y="166" class="mono" font-size="9.5" fill="#64748B">peak week: {max_w} commits · branch: output</text>
</svg>
"""


def main():
    out_path = sys.argv[1] if len(sys.argv) > 1 else "assets/activity-led.svg"
    username = os.environ.get("GITHUB_REPOSITORY_OWNER", "").strip()
    token = os.environ.get("METRICS_TOKEN", "").strip() or os.environ.get("GITHUB_TOKEN", "").strip()
    cal = fetch_calendar(username, token) or synthetic_calendar()
    svg = render_svg(cal, username or "Amirhosein Rabei")
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(svg)
    print(f"Generated {out_path} ({len(svg)} bytes)")


if __name__ == "__main__":
    main()
