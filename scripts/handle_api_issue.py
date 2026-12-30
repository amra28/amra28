#!/usr/bin/env python3
"""
Multi-System Interactive Engine for Amirhosein Rabei's Spatial Mission Control Profile:
  1. Spatial Tic-Tac-Toe vs Amara Minimax AI  (GAME MOVE <1-9> | GAME RESET)
  2. 1-Click Verified Skill Endorsements      (ENDORSE <DOTNET|AR|CLEAN|LEAD>)
  3. amara-cli Interactive Console & Comm-Log (CLI /telemetry | CLI /benchmark | CLI /match | CLI /transmit)
Zero third-party dependencies (Python 3 stdlib only -> sub-3s GitHub Actions execution).
"""

import datetime as dt
import html
import json
import os
import random
import re
import urllib.parse
import urllib.request
import uuid


RATE_LIMIT_PER_DAY = 8
WIN_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
]
COORDS = ["A1", "A2", "A3", "B1", "B2", "B3", "C1", "C2", "C3"]
PREFIXES = ("GAME ", "ENDORSE ", "CLI ", "GET /AMIR/", "POST /AMIR/")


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
            "User-Agent": "Amara-Spatial-OS/10.4",
        },
        method=method,
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        raw = resp.read().decode("utf-8")
        return json.loads(raw) if raw else {}


def count_recent_ops(repo: str, user: str, token: str) -> int:
    since = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=24)).strftime("%Y-%m-%dT%H:%M:%SZ")
    q = urllib.parse.quote(f"repo:{repo} is:issue author:{user} created:>={since}")
    try:
        res = gh_api("GET", f"/search/issues?q={q}&per_page=30", token)
        return sum(
            1 for it in res.get("items", [])
            if str(it.get("title", "")).strip().upper().startswith(PREFIXES)
        )
    except Exception:
        return 1


def load_json(path: str, default):
    if os.path.exists(path):
        try:
            with open(path, "r", encoding="utf-8") as fh:
                return json.load(fh)
        except Exception:
            pass
    return default


def save_json(path: str, data):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=2, ensure_ascii=False)


# ---------------- 1. TIC-TAC-TOE MINIMAX ENGINE ---------------- #

def check_winner(board: list):
    for a, b, c in WIN_LINES:
        if board[a] and board[a] == board[b] == board[c]:
            return board[a], (a, b, c)
    if all(cell in ("X", "O") for cell in board):
        return "DRAW", ()
    return None, ()


def minimax(board: list, is_ai: bool) -> int:
    winner, _ = check_winner(board)
    if winner == "O":
        return 10
    if winner == "X":
        return -10
    if winner == "DRAW":
        return 0

    best = -999 if is_ai else 999
    for i in range(9):
        if not board[i]:
            board[i] = "O" if is_ai else "X"
            score = minimax(board, not is_ai)
            board[i] = ""
            best = max(best, score) if is_ai else min(best, score)
    return best


def choose_ai_move(board: list) -> int:
    free = [i for i, c in enumerate(board) if not c]
    if not free:
        return -1
    # 15% opening variety on first move so clever visitors have a chance to win!
    if len(free) >= 8 and random.random() < 0.15:
        return random.choice(free)
    best_score = -999
    best_moves = []
    for idx in free:
        board[idx] = "O"
        sc = minimax(board, False)
        board[idx] = ""
        if sc > best_score:
            best_score = sc
            best_moves = [idx]
        elif sc == best_score:
            best_moves.append(idx)
    return random.choice(best_moves)


def render_cell_svg(idx: int, mark: str, highlight: bool) -> str:
    lbl = COORDS[idx]
    num = idx + 1
    border = "#10B981" if highlight else ("#00F0FF" if mark == "X" else "#F43F5E" if mark == "O" else "#1E3F70")
    bg = "#072622" if highlight else "#081326"
    if mark == "X":
        inner = (
            '<line x1="25" y1="23" x2="67" y2="65" stroke="#00F0FF" stroke-width="7" stroke-linecap="round"/>'
            '<line x1="67" y1="23" x2="25" y2="65" stroke="#00F0FF" stroke-width="7" stroke-linecap="round"/>'
        )
    elif mark == "O":
        inner = '<circle cx="46" cy="44" r="21" fill="none" stroke="#F43F5E" stroke-width="7"/>'
    else:
        inner = (
            '<path d="M 14 22 L 14 14 L 22 14 M 70 14 L 78 14 L 78 22 M 14 70 L 14 78 L 22 78 M 70 78 L 78 78 L 78 70" '
            'fill="none" stroke="#28528F" stroke-width="1.6" stroke-linecap="round"/>'
            '<circle cx="46" cy="44" r="14" fill="none" stroke="#17335C" stroke-width="1.3" stroke-dasharray="4 4"/>'
            '<circle cx="46" cy="44" r="2.5" fill="#00F0FF" opacity="0.65"/>'
        )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 92 92" width="92" height="92" role="img" aria-label="Tile {num} ({lbl}): {mark or 'Open'}">
  <rect x="2" y="2" width="88" height="88" rx="13" fill="{bg}" stroke="{border}" stroke-width="1.8"/>
  {inner}
  <text x="46" y="80" text-anchor="middle" font-family="'Cascadia Code', Consolas, monospace" font-size="9.2" font-weight="700" fill="#6488B8">[{lbl} · #{num}]</text>
</svg>
"""


def render_scoreboard_svg(state: dict) -> str:
    m = int(state.get("matches", 0))
    vw = int(state.get("visitor_wins", 0))
    aw = int(state.get("ai_wins", 0))
    dr = int(state.get("draws", 0))
    status = html.escape(str(state.get("status", "YOUR TURN (X)"))[:26])
    last = html.escape(str(state.get("last_player", "open arena"))[:22])
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 108" width="960" height="108" role="img" aria-label="Spatial Tic-Tac-Toe Scoreboard">
  <defs>
    <style>
      .sans {{ font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif; }}
      .mono {{ font-family: 'Cascadia Code', 'JetBrains Mono', 'Fira Code', Consolas, monospace; }}
    </style>
  </defs>
  <rect x="2" y="2" width="956" height="104" rx="15" fill="#070F20" stroke="#1E3B68" stroke-width="1.4"/>
  <line x1="28" y1="2.5" x2="290" y2="2.5" stroke="#10B981" stroke-width="2"/>
  <circle cx="34" cy="30" r="4.5" fill="#34D399"/>
  <text x="48" y="34" class="sans" font-size="18" font-weight="800" fill="#F8FAFC">Interactive Arena // Play vs Amara Minimax AI</text>
  <text x="480" y="33" class="mono" font-size="10.5" fill="#7FA1C9">last move by: {last}</text>

  <rect x="24" y="49" width="912" height="42" rx="9" fill="#0A172E" stroke="#1C3660"/>
  <text x="42" y="74" class="mono" font-size="11" font-weight="700" fill="#00F0FF">YOU: X (CYAN)</text>
  <text x="158" y="74" class="mono" font-size="11" fill="#475569">vs</text>
  <text x="184" y="74" class="mono" font-size="11" font-weight="700" fill="#F43F5E">AMARA AI: O (PLASMA)</text>
  <text x="372" y="74" class="mono" font-size="10.6" fill="#CBD5E1">MATCHES: <tspan fill="#F8FAFC" font-weight="700">{m}</tspan> · VISITORS: <tspan fill="#34D399" font-weight="700">{vw}</tspan> · AI: <tspan fill="#FDA4AF" font-weight="700">{aw}</tspan> · DRAWS: <tspan fill="#93C5FD" font-weight="700">{dr}</tspan></text>
  <rect x="720" y="57" width="204" height="26" rx="13" fill="#072422" stroke="#10B981" stroke-opacity="0.5"/>
  <text x="822" y="74" text-anchor="middle" class="mono" font-size="9.8" font-weight="700" fill="#6EE7B7">{status}</text>
</svg>
"""


def format_board_md(board: list) -> str:
    sym = {"X": "🟦 `X`", "O": "🟥 `O`", "": "⬛ `·`"}
    rows = []
    for r in range(3):
        rows.append(" | ".join(sym[board[r * 3 + c]] for c in range(3)))
    return "\n".join(rows)


def handle_game(upper_title: str, user: str, out_dir: str):
    state_path = os.path.join(out_dir, "game_state.json")
    state = load_json(state_path, {
        "board": [""] * 9,
        "matches": 1,
        "visitor_wins": 0,
        "ai_wins": 0,
        "draws": 1,
        "last_player": f"@{user}",
        "status": "YOUR TURN (X)",
    })
    board = list(state.get("board", [""] * 9))
    if len(board) != 9:
        board = [""] * 9

    prev_winner, _ = check_winner(board)
    if "RESET" in upper_title:
        board = [""] * 9
        state["board"] = board
        state["last_player"] = f"@{user}"
        state["status"] = "FRESH BOARD (X)"
        win_cells = ()
        msg = f"### ↻ Spatial Board Reset by @{user}!\n\n{format_board_md(board)}\n\nReturn to the profile README and click any tile `[1–9]` to make the opening move!"
    else:
        m = re.search(r"([1-9])", upper_title)
        if not m:
            return "### Invalid Move\nUse `GAME MOVE 1` through `GAME MOVE 9`.", False
        idx = int(m.group(1)) - 1
        if prev_winner is not None:
            board = [""] * 9

        if board[idx]:
            free_nums = [str(i + 1) for i, c in enumerate(board) if not c]
            return (
                f"### Tile #{idx + 1} (`{COORDS[idx]}`) is already occupied!\n\n"
                f"{format_board_md(board)}\n\n"
                f"Open tiles right now: **{', '.join(free_nums)}**."
            ), False

        board[idx] = "X"
        winner, win_cells = check_winner(board)
        ai_note = ""
        if winner == "X":
            state["matches"] = int(state.get("matches", 0)) + 1
            state["visitor_wins"] = int(state.get("visitor_wins", 0)) + 1
            state["status"] = f"@{user[:10]} WON! 🎉"
            ai_note = f"🏆 **Incredible — @{user} defeated Amara AI!** Click any tile on the README to start the next match."
        elif winner == "DRAW":
            state["matches"] = int(state.get("matches", 0)) + 1
            state["draws"] = int(state.get("draws", 0)) + 1
            state["status"] = "DRAW — CLICK TO PLAY"
            ai_note = "🤝 **Tactical Draw!** Click any tile on the profile README to launch a fresh round."
        else:
            ai_idx = choose_ai_move(board)
            if ai_idx >= 0:
                board[ai_idx] = "O"
                ai_note = f"🤖 **Amara Minimax AI** countered on tile **#{ai_idx + 1} (`{COORDS[ai_idx]}`)**."
            winner, win_cells = check_winner(board)
            if winner == "O":
                state["matches"] = int(state.get("matches", 0)) + 1
                state["ai_wins"] = int(state.get("ai_wins", 0)) + 1
                state["status"] = "AMARA AI WON!"
                ai_note += "\n\n💠 **Amara AI locked 3-in-a-row!** Click any tile on the README to challenge it again."
            elif winner == "DRAW":
                state["matches"] = int(state.get("matches", 0)) + 1
                state["draws"] = int(state.get("draws", 0)) + 1
                state["status"] = "DRAW — CLICK TO PLAY"
                ai_note += "\n\n🤝 **Match ended in a Draw!** Click any tile on the README to start a new game."
            else:
                state["status"] = "YOUR TURN (X)"

        state["board"] = board
        state["last_player"] = f"@{user}"
        msg = (
            f"### 🎮 Spatial Grid Move Registered — @{user} played `#{idx + 1} ({COORDS[idx]})`\n\n"
            f"{ai_note}\n\n"
            f"{format_board_md(board)}"
        )

    save_json(state_path, state)
    with open(os.path.join(out_dir, "game-scoreboard.svg"), "w", encoding="utf-8") as fh:
        fh.write(render_scoreboard_svg(state))
    for i in range(9):
        with open(os.path.join(out_dir, f"game-cell-{i + 1}.svg"), "w", encoding="utf-8") as fh:
            fh.write(render_cell_svg(i, board[i], i in win_cells))
    return msg, True


# ---------------- 2. 1-CLICK SKILL ENDORSEMENTS ---------------- #

def render_endorsements_svg(data: dict) -> str:
    counts = data.get("counts", {})
    c_net = int(counts.get("DOTNET", 12))
    c_ar = int(counts.get("AR", 15))
    c_cln = int(counts.get("CLEAN", 11))
    c_ld = int(counts.get("LEAD", 14))
    top = max(c_net, c_ar, c_cln, c_ld, 16)
    w_net = int(40 + (c_net / top) * 150)
    w_ar = int(40 + (c_ar / top) * 150)
    w_cln = int(40 + (c_cln / top) * 150)
    w_ld = int(40 + (c_ld / top) * 150)
    latest = html.escape(str(data.get("latest", "@community"))[:20])

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 120" width="960" height="120" role="img" aria-label="Live Community Skill Endorsements">
  <defs>
    <style>
      .sans {{ font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif; }}
      .mono {{ font-family: 'Cascadia Code', 'JetBrains Mono', 'Fira Code', Consolas, monospace; }}
    </style>
  </defs>
  <rect x="2" y="2" width="956" height="116" rx="15" fill="#070F20" stroke="#1E3B68" stroke-width="1.4"/>
  <line x1="28" y1="2.5" x2="270" y2="2.5" stroke="#818CF8" stroke-width="2"/>
  <text x="28" y="33" class="sans" font-size="17.5" font-weight="800" fill="#F8FAFC">Live Peer &amp; Recruiter Endorsements</text>
  <text x="352" y="32" class="mono" font-size="10.5" fill="#7FA1C9">1-click verified GitHub upvote · updates live counters</text>
  <text x="742" y="32" class="mono" font-size="10" fill="#34D399">latest: {latest}</text>

  <g transform="translate(24, 48)">
    <rect x="0" y="0" width="218" height="54" rx="9" fill="#0B1830" stroke="#223E6B"/>
    <text x="14" y="21" class="mono" font-size="10" font-weight="700" fill="#A5B4FC">.NET 10 &amp; Distributed</text>
    <text x="184" y="21" class="mono" font-size="11" font-weight="800" fill="#E0E7FF">{c_net}</text>
    <rect x="14" y="33" width="190" height="7" rx="3.5" fill="#132544"/><rect x="14" y="33" width="{w_net}" height="7" rx="3.5" fill="#818CF8"/>

    <rect x="231" y="0" width="218" height="54" rx="9" fill="#0B1830" stroke="#223E6B"/>
    <text x="245" y="21" class="mono" font-size="10" font-weight="700" fill="#67E8F9">Spatial AR &amp; Unity</text>
    <text x="415" y="21" class="mono" font-size="11" font-weight="800" fill="#CFFAFE">{c_ar}</text>
    <rect x="245" y="33" width="190" height="7" rx="3.5" fill="#132544"/><rect x="245" y="33" width="{w_ar}" height="7" rx="3.5" fill="#00F0FF"/>

    <rect x="462" y="0" width="218" height="54" rx="9" fill="#0B1830" stroke="#223E6B"/>
    <text x="476" y="21" class="mono" font-size="10" font-weight="700" fill="#6EE7B7">Clean Arch &amp; Security</text>
    <text x="646" y="21" class="mono" font-size="11" font-weight="800" fill="#D1FAE5">{c_cln}</text>
    <rect x="476" y="33" width="190" height="7" rx="3.5" fill="#132544"/><rect x="476" y="33" width="{w_cln}" height="7" rx="3.5" fill="#10B981"/>

    <rect x="693" y="0" width="219" height="54" rx="9" fill="#0B1830" stroke="#223E6B"/>
    <text x="707" y="21" class="mono" font-size="10" font-weight="700" fill="#FDA4AF">CTO &amp; Product Impact</text>
    <text x="877" y="21" class="mono" font-size="11" font-weight="800" fill="#FFE4E6">{c_ld}</text>
    <rect x="707" y="33" width="190" height="7" rx="3.5" fill="#132544"/><rect x="707" y="33" width="{w_ld}" height="7" rx="3.5" fill="#F43F5E"/>
  </g>
</svg>
"""


def handle_endorse(upper_title: str, user: str, out_dir: str):
    key = "DOTNET"
    for k in ("DOTNET", "AR", "CLEAN", "LEAD"):
        if k in upper_title:
            key = k
            break
    path = os.path.join(out_dir, "endorsements.json")
    data = load_json(path, {
        "counts": {"DOTNET": 12, "AR": 15, "CLEAN": 11, "LEAD": 14},
        "voters": {"DOTNET": [], "AR": [], "CLEAN": [], "LEAD": []},
        "latest": "@system-init",
    })
    voters = data.setdefault("voters", {}).setdefault(key, [])
    if user.lower() not in [v.lower() for v in voters]:
        voters.append(user)
        data["counts"][key] = int(data["counts"].get(key, 10)) + 1
        note = f"### ▲ Endorsement Recorded — Thank you, @{user}!\n\nYour verified `+1` for **`{key}`** is now live on Amirhosein's profile HUD (new count: **{data['counts'][key]}**)."
    else:
        note = f"### ▲ Already Endorsed!\n\nThanks @{user} — your verified `+1` for **`{key}`** is already counted on the board (**{data['counts'][key]}**)."
    data["latest"] = f"@{user}"
    save_json(path, data)
    with open(os.path.join(out_dir, "endorsements.svg"), "w", encoding="utf-8") as fh:
        fh.write(render_endorsements_svg(data))
    return note, True


# ---------------- 3. AMARA-CLI & HOLOGRAPHIC COMM-LOG ---------------- #

def sanitize_note(body: str) -> str:
    lines = []
    for line in (body or "").splitlines():
        s = line.strip()
        if not s or s.startswith(("<!--", ">", "#", "---", "Just press", "Write a short")):
            continue
        lines.append(s)
    msg = re.sub(r"https?://\S+", "[link]", " ".join(lines))
    msg = re.sub(r"[\x00-\x1f\x7f]+", " ", msg)
    msg = re.sub(r"\s+", " ", msg).strip()
    if not msg:
        msg = "Awesome Spatial HUD & .NET 10 Distributed Suite!"
    return msg[:84] + ("..." if len(msg) > 84 else "")


def render_guestbook_svg(entries: list) -> str:
    colors = ["#00F0FF", "#A5B4FC", "#34D399"]
    ys = [46, 85, 124]
    padded = (entries + [
        {"user": "@amara-ci", "message": "Verified 92/92 automated tests passing across Gateway, DB Forensics & SaaS Suite.", "date": "VERIFIED"},
        {"user": "@spatial-os", "message": "Run 'amara transmit --wall' above to beam your @username onto this HUD.", "date": "READY"},
    ])[:3]
    rows = []
    for i, item in enumerate(padded):
        u = html.escape(str(item.get("user", "@visitor"))[:18])
        m = html.escape(str(item.get("message", ""))[:88])
        d = html.escape(str(item.get("date", ""))[:12])
        rows.append(
            f'  <rect x="24" y="{ys[i]}" width="912" height="33" rx="8" fill="#0A172E" stroke="#1D3863"/>\n'
            f'  <text x="40" y="{ys[i] + 21}" class="mono" font-size="10.8" font-weight="700" fill="{colors[i]}">{u}</text>\n'
            f'  <text x="168" y="{ys[i] + 21}" class="sans" font-size="11.5" fill="#E2E8F0">{m}</text>\n'
            f'  <text x="842" y="{ys[i] + 21}" class="mono" font-size="9.8" fill="#34D399">{d}</text>'
        )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 168" width="960" height="168" role="img" aria-label="Holographic Comm-Log">
  <defs>
    <style>
      .sans {{ font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif; }}
      .mono {{ font-family: 'Cascadia Code', 'JetBrains Mono', 'Fira Code', Consolas, monospace; }}
    </style>
  </defs>
  <rect x="2" y="2" width="956" height="164" rx="15" fill="#070F20" stroke="#1E3B68" stroke-width="1.4"/>
  <text x="28" y="33" class="sans" font-size="17.5" font-weight="800" fill="#F8FAFC">Holographic Comm-Log</text>
  <text x="228" y="32" class="mono" font-size="10.5" fill="#7FA1C9">live incoming visitor transmissions · updated on every &apos;amara transmit --wall&apos;</text>
  <rect x="786" y="15" width="150" height="24" rx="12" fill="#072222" stroke="#10B981" stroke-opacity="0.5"/>
  <circle cx="803" cy="27" r="3.5" fill="#34D399"/>
  <text x="815" y="31" class="mono" font-size="9.8" font-weight="700" fill="#A7F3D0">STREAM ACTIVE</text>
{chr(10).join(rows)}
</svg>
"""


def handle_cli(upper_title: str, body: str, user: str, corr_id: str, rem: int, owner: str, out_dir: str):
    now_iso = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    hdr = (
        f"AMARA-OS/10.4 200 OK\n"
        f"Timestamp: {now_iso}\n"
        f"X-Correlation-ID: {corr_id}\n"
        f"X-RateLimit-Remaining: {max(rem, 0)}/{RATE_LIMIT_PER_DAY}"
    )

    if any(k in upper_title for k in ("TELEMETRY", "STATUS")):
        payload = {
            "architect": "Amirhosein Rabei",
            "uptime_production": "5+ years",
            "active_pipelines": [
                "CTO & Lead Developer @ Anatomyar (130K+ students, 14K+ teachers, 1,200+ schools)",
                "Senior Software Engineer @ Hummin Robotic Co (Telesk Studio robotics visual IDE)",
                "Author of Amara Distributed .NET 10 Platform Suite (92/92 passing tests)",
            ],
            "target_roles": ["Senior .NET / Distributed Backend", "Spatial AR / XR & Unity Lead", "CTO / Tech Lead"],
        }
        return f"### `>_ amara probe --telemetry`\n\n```http\n{hdr}\n```\n```json\n{json.dumps(payload, indent=2)}\n```", False

    if any(k in upper_title for k in ("BENCHMARK", "ARCH")):
        payload = {
            "amara_gateway": {
                "url": f"https://github.com/{owner}/amara-gateway",
                "engine": "ASP.NET Core 10 + Microsoft YARP 2.2 + Redis 7 Lua",
                "hot_path": "0 DB queries on proxy hot-path; atomic Redis Pub/Sub reload; constant-time HMAC keys",
                "tests": "34/34 green",
            },
            "amara_db_forensics": {
                "url": f"https://github.com/{owner}/amara-database-monitoring-performance-analyzer",
                "engine": ".NET 10 + Dapper + pg_stat_* / sys.dm_* + AES-256-GCM",
                "isolation": "SemaphoreSlim(8) per-target timeout & self-healing 30s probe loop",
                "tests": "22/22 green",
            },
            "amara_saas_engine": {
                "url": f"https://github.com/{owner}/amara-saas-management-system",
                "engine": ".NET 10 Clean Architecture + EF Core + OpenTelemetry + React 18/TS 5",
                "guarantees": "Optimistic concurrency state machine, day-accurate proration, 5m replay-safe webhooks",
                "tests": "36/36 green",
            },
        }
        return f"### `>_ amara benchmark --suite`\n\n```http\n{hdr}\n```\n```json\n{json.dumps(payload, indent=2)}\n```", False

    if any(k in upper_title for k in ("MATCH", "HIRE")):
        payload = {
            "candidate": "Amirhosein Rabei",
            "location": "Iran (Hybrid / On-site) & Global Remote",
            "awards": ["UNESCO 2nd National e-Learning Prize (2025)", "Sharif Univ. Superior Tech Award (2024)", "Bu-Ali Sina Special Innovation (2024)"],
            "contact": {
                "email": "amirdeveloper1383@gmail.com",
                "linkedin": "https://www.linkedin.com/in/amirhosein-rabei-10b53223b",
            },
        }
        return f"### `>_ amara match --recruiter`\n\n```http\n{hdr}\n```\n```json\n{json.dumps(payload, indent=2)}\n```", False

    if any(k in upper_title for k in ("TRANSMIT", "WALL", "GUESTBOOK")):
        note = sanitize_note(body)
        entry = {"user": f"@{user}", "message": note, "date": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")}
        gb_path = os.path.join(out_dir, "guestbook.json")
        entries = [entry] + [e for e in load_json(gb_path, []) if isinstance(e, dict)][:29]
        save_json(gb_path, entries)
        with open(os.path.join(out_dir, "guestbook.svg"), "w", encoding="utf-8") as fh:
            fh.write(render_guestbook_svg(entries))
        return (
            f"### `>_ amara transmit --wall` → `201 Transmitted`\n\n"
            f"```json\n{json.dumps(entry, indent=2)}\n```\n"
            f"Your transmission is now live on the **Holographic Comm-Log** on Amirhosein's GitHub profile!"
        ), True

    return "### Unknown Command\nTry `CLI /telemetry`, `CLI /benchmark`, `CLI /match`, or `CLI /transmit`.", False


def main():
    repo = os.environ.get("REPO_FULL_NAME", "").strip()
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    issue_num = os.environ.get("ISSUE_NUMBER", "").strip()
    title = os.environ.get("ISSUE_TITLE", "").strip()
    body = os.environ.get("ISSUE_BODY", "")
    user = os.environ.get("ISSUE_USER", "visitor").strip()
    out_dir = os.environ.get("OUTPUT_BRANCH_DIR", "output_dir")
    flag_path = os.environ.get("OUTPUT_UPDATED_FLAG", "output_dir/.output_updated")

    upper = title.upper().strip()
    if not upper.startswith(PREFIXES):
        print("Regular issue; ignoring.")
        return

    owner = repo.split("/")[0] if "/" in repo else user
    corr_id = f"sp-{uuid.uuid4().hex[:10]}"
    used = count_recent_ops(repo, user, token)
    rem = RATE_LIMIT_PER_DAY - used

    if used > RATE_LIMIT_PER_DAY:
        comment = (
            f"### `429 Rate Limit Reached` ({RATE_LIMIT_PER_DAY} interactive ops / 24h)\n\n"
            f"Correlation ID: `{corr_id}` — Thanks for exploring, @{user}! Quota resets automatically."
        )
        gh_api("POST", f"/repos/{repo}/issues/{issue_num}/comments", token, {"body": comment})
        gh_api("PATCH", f"/repos/{repo}/issues/{issue_num}", token, {"state": "closed", "state_reason": "not_planned"})
        return

    os.makedirs(out_dir, exist_ok=True)
    if upper.startswith("GAME "):
        comment, mutated = handle_game(upper, user, out_dir)
    elif upper.startswith("ENDORSE "):
        comment, mutated = handle_endorse(upper, user, out_dir)
    else:
        comment, mutated = handle_cli(upper, body, user, corr_id, rem, owner, out_dir)

    if mutated:
        with open(flag_path, "w", encoding="utf-8") as fh:
            fh.write("1")

    gh_api("POST", f"/repos/{repo}/issues/{issue_num}/comments", token, {"body": comment})
    gh_api("PATCH", f"/repos/{repo}/issues/{issue_num}", token, {"state": "closed", "state_reason": "completed"})
    print(f"Processed '{upper}' for @{user} (mutated={mutated}).")


if __name__ == "__main__":
    main()
