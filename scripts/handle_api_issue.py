#!/usr/bin/env python3
"""
Interactive GitHub Issues REST API & Live Guestbook Handler for Amirhosein Rabei's Profile.
Triggered by .github/workflows/api.yml on issues: [opened].
Uses only Python 3 standard library for sub-3-second execution & zero supply-chain risk.
"""

import datetime as dt
import html
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import uuid


RATE_LIMIT_PER_DAY = 5


def gh_api(method: str, path: str, token: str, payload=None):
    url = f"https://api.github.com{path}"
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(
        url,
        data=data,
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "Content-Type": "application/json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "Amara-Profile-API-Gateway/10.0",
        },
        method=method,
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        raw = resp.read().decode("utf-8")
        return json.loads(raw) if raw else {}


def count_recent_requests(repo: str, user: str, token: str) -> int:
    since = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=24)).strftime("%Y-%m-%dT%H:%M:%SZ")
    q = urllib.parse.quote(f"repo:{repo} is:issue author:{user} created:>={since}")
    try:
        res = gh_api("GET", f"/search/issues?q={q}&per_page=20", token)
        items = res.get("items", [])
        api_items = [
            it for it in items
            if str(it.get("title", "")).strip().upper().startswith(("GET /AMIR/", "POST /AMIR/"))
        ]
        return len(api_items)
    except Exception:
        return 1


def sanitize_guestbook_note(body: str) -> str:
    lines = []
    for line in (body or "").splitlines():
        s = line.strip()
        if not s or s.startswith(("<!--", ">", "#", "---", "Just press", "Write a short")):
            continue
        lines.append(s)
    msg = " ".join(lines).strip()
    msg = re.sub(r"https?://\S+", "[link]", msg)
    msg = re.sub(r"[\x00-\x1f\x7f]+", " ", msg)
    msg = re.sub(r"\s+", " ", msg).strip()
    if not msg:
        msg = "Stopped by to check out the architecture & say hi!"
    if len(msg) > 84:
        msg = msg[:81].rstrip() + "..."
    return msg


def render_guestbook_svg(entries: list) -> str:
    rows = []
    y_positions = [48, 88, 128]
    colors = ["#34D399", "#38BDF8", "#C084FC"]
    padded = (entries + [
        {"user": "@telemetry", "message": "Amara Gateway · DB Analyzer · SaaS Engine verified (92/92 tests green).", "date": "verified"},
        {"user": "@amara-bot", "message": "Click POST /amir/wall above to add your @username & message right here!", "date": "ready"},
    ])[:3]

    for idx, item in enumerate(padded):
        y = y_positions[idx]
        u = html.escape(str(item.get("user", "@visitor"))[:20])
        m = html.escape(str(item.get("message", ""))[:86])
        d = html.escape(str(item.get("date", ""))[:14])
        c = colors[idx % len(colors)]
        rows.append(
            f'  <rect x="26" y="{y}" width="868" height="34" rx="8" fill="#111521" stroke="#232D42"/>\n'
            f'  <text x="42" y="{y + 21}" class="mono" font-size="11" font-weight="700" fill="{c}">{u}</text>\n'
            f'  <text x="172" y="{y + 21}" class="sans" font-size="11.5" fill="#E2E8F0">{m}</text>\n'
            f'  <text x="808" y="{y + 21}" class="mono" font-size="10" fill="#64748B">{d}</text>'
        )

    rows_xml = "\n".join(rows)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 174" width="920" height="174" role="img" aria-label="Live Visitor Guestbook">
  <title>Live Visitor Guestbook Wall</title>
  <defs>
    <style>
      .sans {{ font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif; }}
      .mono {{ font-family: 'Cascadia Code', 'JetBrains Mono', 'Fira Code', Consolas, monospace; }}
    </style>
    <pattern id="gbGrid" width="20" height="20" patternUnits="userSpaceOnUse">
      <circle cx="10" cy="10" r="1" fill="#1C2335"/>
    </pattern>
  </defs>

  <rect x="2" y="2" width="916" height="170" rx="16" fill="#0B0D13" stroke="#1E2638" stroke-width="1.5"/>
  <rect x="3" y="3" width="914" height="168" rx="15" fill="url(#gbGrid)"/>

  <text x="28" y="34" class="sans" font-size="18" font-weight="800" fill="#F8FAFC">Live Visitor Wall</text>
  <text x="192" y="33" class="mono" font-size="11" fill="#64748B">stream · guestbook.json · auto-rendered on every POST /amir/wall</text>
  <rect x="748" y="16" width="146" height="24" rx="12" fill="#0E221D" stroke="#10B981" stroke-opacity="0.45"/>
  <circle cx="764" cy="28" r="3.5" fill="#10B981"/>
  <text x="775" y="32" class="mono" font-size="10" font-weight="700" fill="#6EE7B7">LIVE STREAM</text>

{rows_xml}
</svg>
"""


def build_response(route: str, user: str, body: str, corr_id: str, remaining: int, repo_owner: str):
    now_iso = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    headers_block = (
        f"HTTP/1.1 {{status}}\n"
        f"Date: {now_iso}\n"
        f"Content-Type: application/json; charset=utf-8\n"
        f"X-Powered-By: AmaraGateway/10.0 (.NET 10 / YARP-inspired Actions Runtime)\n"
        f"X-Correlation-ID: {corr_id}\n"
        f"X-RateLimit-Limit: {RATE_LIMIT_PER_DAY}\n"
        f"X-RateLimit-Remaining: {max(remaining, 0)}"
    )

    if route.startswith("GET /AMIR/STATUS"):
        payload = {
            "developer": "Amirhosein Rabei",
            "status": "online_and_building",
            "current_roles": [
                "CTO & Lead Developer @ Anatomyar (130K+ students, 1,200+ schools)",
                "Senior Software Engineer @ Hummin Robotic Co (Telesk Studio)",
            ],
            "active_focus": [
                "High-throughput .NET 10 distributed systems (YARP, Redis Lua, Clean Architecture)",
                "AI & Computer Vision spatial AR engines in Unity & C#",
                "Visual block-to-hardware compilers for classroom robotics",
            ],
            "open_to": [".NET / Backend Engineering", "Unity & AR/XR Engineering", "CTO / Tech Lead"],
            "location_modes": ["Iran (Hybrid / On-site)", "International Remote"],
            "timestamp_utc": now_iso,
        }
        return (
            f"### `200 OK` — Live Runtime Telemetry for @{user}\n\n"
            f"```http\n{headers_block.format(status='200 OK')}\n```\n"
            f"```json\n{json.dumps(payload, indent=2)}\n```\n"
            f"> Closed automatically by **Amara Profile Gateway**."
        ), "completed", None

    if route.startswith(("GET /AMIR/ARCH", "GET /AMIR/ARCHITECTURE")):
        payload = {
            "open_source_suite": {
                "amara_gateway": {
                    "repo": f"https://github.com/{repo_owner}/amara-gateway",
                    "stack": ["ASP.NET Core 10", "Microsoft YARP 2.2", "PostgreSQL 17", "Redis 7 Lua", "React 18", "k6"],
                    "highlights": "Zero-DB hot path, constant-time HMAC-SHA256 keys, zero-downtime Redis Pub/Sub reload, SSRF protection",
                    "tests": "34 passing",
                },
                "amara_db_analyzer": {
                    "repo": f"https://github.com/{repo_owner}/amara-database-monitoring-performance-analyzer",
                    "stack": [".NET 10", "Dapper", "EF Core", "pg_stat_* & sys.dm_*", "AES-256-GCM", "React 18"],
                    "highlights": "Fault-isolated SemaphoreSlim(8) self-healing probe, query fingerprinting, read-only execution plan explainer",
                    "tests": "22 passing",
                },
                "amara_saas_system": {
                    "repo": f"https://github.com/{repo_owner}/amara-saas-management-system",
                    "stack": [".NET 10 Clean Architecture", "EF Core", "Redis Quotas", "OpenTelemetry", "React 18 + TS 5"],
                    "highlights": "Strict tenant isolation, optimistic-concurrency subscription state machine, day-accurate proration, signed webhooks",
                    "tests": "36 passing",
                },
            },
            "production_ar_platform": {
                "product": "Anatomyar",
                "scale": "130,000+ students · 14,000+ teachers · 1,200+ schools",
                "recognition": ["UNESCO 2nd National e-Learning Award (2025)", "Ministry of Education Grade-1 Accreditation"],
            },
        }
        return (
            f"### `200 OK` — System Architecture Specification\n\n"
            f"```http\n{headers_block.format(status='200 OK')}\n```\n"
            f"```json\n{json.dumps(payload, indent=2)}\n```\n"
            f"> Tip: Click any of the **Amara Suite** cards on the profile README to explore full Mermaid diagrams and source code."
        ), "completed", None

    if route.startswith("GET /AMIR/HIRE"):
        payload = {
            "candidate": "Amirhosein Rabei",
            "experience_years": "5+ years shipping & leading production software",
            "best_fit_roles": [
                "Senior / Mid-Senior C# & .NET Backend Engineer",
                "Unity 3D / AR / XR & Computer Vision Engineer",
                "Technical Lead / EdTech & Product Engineering Lead",
            ],
            "collaboration": ["Full-time", "Contract / Consulting", "Remote or Iran Hybrid"],
            "languages": ["Persian (Native)", "Azerbaijani (Native)", "Turkish (Native)", "English (Professional Working)"],
            "direct_contact": {
                "email": "amirdeveloper1383@gmail.com",
                "linkedin": "https://www.linkedin.com/in/amirhosein-rabei-10b53223b",
            },
        }
        return (
            f"### `200 OK` — Hiring & Collaboration Fast-Track\n\n"
            f"```http\n{headers_block.format(status='200 OK')}\n```\n"
            f"```json\n{json.dumps(payload, indent=2)}\n```\n"
            f"Reach out directly anytime at **amirdeveloper1383@gmail.com** or on **[LinkedIn](https://www.linkedin.com/in/amirhosein-rabei-10b53223b)**!"
        ), "completed", None

    if route.startswith(("POST /AMIR/WALL", "POST /AMIR/GUESTBOOK")):
        note = sanitize_guestbook_note(body)
        entry = {
            "user": f"@{user}",
            "message": note,
            "date": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d"),
        }
        payload = {
            "created": True,
            "entry": entry,
            "readme_card": "output/guestbook.svg (updated live on profile!)",
        }
        return (
            f"### `201 Created` — Signed Live Profile Guestbook!\n\n"
            f"```http\n{headers_block.format(status='201 Created')}\n```\n"
            f"```json\n{json.dumps(payload, indent=2)}\n```\n"
            f"Thanks for stopping by, **@{user}**! Your note has been rendered onto the live **Visitor Wall SVG** on Amirhosein's profile."
        ), "completed", entry

    return None, None, None


def main():
    repo = os.environ.get("REPO_FULL_NAME", "").strip()
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    issue_num = os.environ.get("ISSUE_NUMBER", "").strip()
    title = os.environ.get("ISSUE_TITLE", "").strip()
    body = os.environ.get("ISSUE_BODY", "")
    user = os.environ.get("ISSUE_USER", "visitor").strip()
    guestbook_json_path = os.environ.get("GUESTBOOK_JSON_PATH", "output_dir/guestbook.json")
    guestbook_svg_path = os.environ.get("GUESTBOOK_SVG_PATH", "output_dir/guestbook.svg")
    updated_flag_path = os.environ.get("GUESTBOOK_UPDATED_FLAG", "output_dir/.guestbook_updated")

    upper_title = title.upper().strip()
    if not upper_title.startswith(("GET /AMIR/", "POST /AMIR/")):
        print("Not an API request issue; leaving open untouched.")
        return

    repo_owner = repo.split("/")[0] if "/" in repo else user
    corr_id = f"ag-{uuid.uuid4().hex[:12]}"
    used_today = count_recent_requests(repo, user, token)
    remaining = RATE_LIMIT_PER_DAY - used_today

    if used_today > RATE_LIMIT_PER_DAY:
        now_iso = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        comment = (
            f"### `429 Too Many Requests` — Rate Limit Exceeded\n\n"
            f"```http\nHTTP/1.1 429 Too Many Requests\nDate: {now_iso}\n"
            f"X-Powered-By: AmaraGateway/10.0\nX-Correlation-ID: {corr_id}\n"
            f"X-RateLimit-Limit: {RATE_LIMIT_PER_DAY}\nX-RateLimit-Remaining: 0\nRetry-After: 3600\n```\n"
            f"```json\n{json.dumps({'error': 'rate_limit_exceeded', 'limit_per_24h': RATE_LIMIT_PER_DAY, 'caller': '@' + user}, indent=2)}\n```"
        )
        gh_api("POST", f"/repos/{repo}/issues/{issue_num}/comments", token, {"body": comment})
        gh_api("PATCH", f"/repos/{repo}/issues/{issue_num}", token, {"state": "closed", "state_reason": "not_planned"})
        return

    comment, close_reason, guestbook_entry = build_response(
        upper_title, user, body, corr_id, remaining, repo_owner
    )
    if not comment:
        comment = (
            f"### `404 Not Found` — Unknown Endpoint\n\n"
            f"Available routes: `GET /amir/status`, `GET /amir/arch`, `GET /amir/hire`, `POST /amir/wall`."
        )
        close_reason = "not_planned"

    if guestbook_entry is not None:
        os.makedirs(os.path.dirname(os.path.abspath(guestbook_json_path)), exist_ok=True)
        existing = []
        if os.path.exists(guestbook_json_path):
            try:
                with open(guestbook_json_path, "r", encoding="utf-8") as fh:
                    existing = json.load(fh)
            except Exception:
                existing = []
        existing = [guestbook_entry] + [e for e in existing if isinstance(e, dict)][:29]
        with open(guestbook_json_path, "w", encoding="utf-8") as fh:
            json.dump(existing, fh, indent=2, ensure_ascii=False)
        svg_xml = render_guestbook_svg(existing)
        with open(guestbook_svg_path, "w", encoding="utf-8") as fh:
            fh.write(svg_xml)
        with open(updated_flag_path, "w", encoding="utf-8") as fh:
            fh.write("1")

    gh_api("POST", f"/repos/{repo}/issues/{issue_num}/comments", token, {"body": comment})
    gh_api("PATCH", f"/repos/{repo}/issues/{issue_num}", token, {"state": "closed", "state_reason": close_reason})
    print(f"Handled {upper_title} for @{user} (correlation={corr_id}).")


if __name__ == "__main__":
    main()
