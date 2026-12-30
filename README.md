<div align="center">

<!-- 1. HOLOGRAPHIC SPATIAL MISSION CONTROL COCKPIT -->
<img src="./assets/hero.svg" width="100%" alt="Amirhosein Rabei — CTO & Lead Developer at Anatomyar (130K+ students, 1,200+ schools, UNESCO 2025 Laureate), Senior Software Engineer at Hummin Robotics, .NET 10 Distributed Systems & Spatial AR/XR Architect" />

<p align="center">
  <a href="https://www.linkedin.com/in/amirhosein-rabei-10b53223b"><img src="./assets/btn-linkedin.svg" height="38" alt="LinkedIn" /></a>&nbsp;
  <a href="mailto:amirdeveloper1383@gmail.com"><img src="./assets/btn-email.svg" height="38" alt="Email Me" /></a>&nbsp;
  <a href="https://github.com/__GITHUB_USERNAME__?tab=repositories"><img src="./assets/btn-projects.svg" height="38" alt="Amara 3x Open-Source Platforms" /></a>&nbsp;
  <a href="https://github.com/__GITHUB_USERNAME__/__GITHUB_USERNAME__/issues/new?title=GAME+MOVE+5&body=Just+press+%22Submit+new+issue%22+to+place+X+on+center+tile+%235+%28B2%29+against+Amara+Minimax+AI!"><img src="./assets/btn-api.svg" height="38" alt="Play vs Amara AI" /></a>&nbsp;
  <a href="./assets/Amirhosein-Rabei-Resume.pdf"><img src="./assets/btn-resume.svg" height="38" alt="Resume PDF" /></a>
</p>

<!-- 2. FLAGSHIP OPEN-SOURCE DISTRIBUTED PLATFORMS (THE AMARA SUITE) -->
<img src="./assets/section-projects.svg" width="100%" alt="Flagship Open-Source Architecture — The Amara Suite (92/92 automated tests passing)" />

<a href="https://github.com/__GITHUB_USERNAME__/amara-gateway">
  <img src="./assets/proj-gateway.svg" width="100%" alt="Amara Gateway — Multi-Tenant API Gateway & Control Plane on ASP.NET Core 10 + Microsoft YARP 2.2, Redis 7 Lua rate limiters, zero-DB hot path (34 tests passing)" />
</a>

<a href="https://github.com/__GITHUB_USERNAME__/amara-database-monitoring-performance-analyzer">
  <img src="./assets/proj-dbmonitor.svg" width="100%" alt="Amara Database Monitoring & Performance Analyzer — PostgreSQL & SQL Server observability on .NET 10, SemaphoreSlim(8) probes, query fingerprinting & AES-256-GCM (22 tests passing)" />
</a>

<a href="https://github.com/__GITHUB_USERNAME__/amara-saas-management-system">
  <img src="./assets/proj-saas.svg" width="100%" alt="Amara SaaS Management System — Multi-Tenant Subscription State Machine, Day-Accurate Proration & Quota Metering on .NET 10 Clean Architecture + React 18 + TypeScript 5 (36 tests passing)" />
</a>

</div>

<details>
<summary><strong>⚡ Expand Live Multi-System Topology &amp; Request Lifecycle (Zero-Reload Interactive Blueprint)</strong></summary>

```mermaid
flowchart LR
    subgraph Edge["Amara Gateway (.NET 10 + YARP 2.2)"]
        DP["Data Plane :8080<br/>Zero-DB Hot Path · HMAC-SHA256"]
        RL["Redis 7 Atomic Lua<br/>Sliding Window / Token Bucket"]
        CP["Control Plane :5000<br/>Pub/Sub Zero-Downtime Reload"]
        DP <--> RL
        CP -.->|amaragateway:config:reload| DP
    end

    subgraph SaaS["Amara SaaS Engine (Clean Arch)"]
        FSM["Subscription State Machine<br/>Optimistic Concurrency · Grace Period"]
        PRO["Day-Accurate Proration<br/>Idempotent Invoicing & Webhooks"]
        FSM --> PRO
    end

    subgraph DBM["Amara DB Forensics"]
        PRB["Self-Healing Probe (30s)<br/>SemaphoreSlim(8) · AES-256-GCM"]
        STAT["pg_stat_* & sys.dm_*<br/>Query Fingerprinting & Plan Explainer"]
        PRB --> STAT
    end

    DP -->|Proxied Traffic| SaaS
    DBM -.->|Read-Only Telemetry| SaaS
```

</details>

<br />

<div align="center">

<!-- 3. 4-QUADRANT BENTO COCKPIT: EXPERIENCE, UNESCO AWARDS, ROBOTICS & TECH RADAR -->
<img src="./assets/bento-overview.svg" width="100%" alt="Engineering Bento Cockpit — CTO at Anatomyar (130K+ students, 1,200+ schools), UNESCO & 4x National Awards, Hummin Robotics (Telesk Studio), and Full-Spectrum Tech Radar" />

<br />

<!-- 4. INTERACTIVE ARENA #1: LIVE MULTIPLAYER SPATIAL TIC-TAC-TOE vs AMARA MINIMAX AI -->
<img src="./assets/game-scoreboard.svg" width="100%" alt="Interactive Spatial Tic-Tac-Toe vs Amara Minimax AI — Click any open tile below to play live on GitHub!" />

<p align="center">
  <a href="https://github.com/__GITHUB_USERNAME__/__GITHUB_USERNAME__/issues/new?title=GAME+MOVE+1&body=Press+%22Submit+new+issue%22+to+place+X+on+Tile+%231+%28A1%29.+Amara+Minimax+AI+counters+in+~5+seconds!"><img src="./assets/game-cell-1.svg" width="88" height="88" alt="Tile 1 (A1)" /></a>&nbsp;&nbsp;
  <a href="https://github.com/__GITHUB_USERNAME__/__GITHUB_USERNAME__/issues/new?title=GAME+MOVE+2&body=Press+%22Submit+new+issue%22+to+place+X+on+Tile+%232+%28A2%29.+Amara+Minimax+AI+counters+in+~5+seconds!"><img src="./assets/game-cell-2.svg" width="88" height="88" alt="Tile 2 (A2)" /></a>&nbsp;&nbsp;
  <a href="https://github.com/__GITHUB_USERNAME__/__GITHUB_USERNAME__/issues/new?title=GAME+MOVE+3&body=Press+%22Submit+new+issue%22+to+place+X+on+Tile+%233+%28A3%29.+Amara+Minimax+AI+counters+in+~5+seconds!"><img src="./assets/game-cell-3.svg" width="88" height="88" alt="Tile 3 (A3)" /></a>
  <br />
  <a href="https://github.com/__GITHUB_USERNAME__/__GITHUB_USERNAME__/issues/new?title=GAME+MOVE+4&body=Press+%22Submit+new+issue%22+to+place+X+on+Tile+%234+%28B1%29.+Amara+Minimax+AI+counters+in+~5+seconds!"><img src="./assets/game-cell-4.svg" width="88" height="88" alt="Tile 4 (B1)" /></a>&nbsp;&nbsp;
  <a href="https://github.com/__GITHUB_USERNAME__/__GITHUB_USERNAME__/issues/new?title=GAME+MOVE+5&body=Press+%22Submit+new+issue%22+to+place+X+on+Tile+%235+%28B2%29.+Amara+Minimax+AI+counters+in+~5+seconds!"><img src="./assets/game-cell-5.svg" width="88" height="88" alt="Tile 5 (B2)" /></a>&nbsp;&nbsp;
  <a href="https://github.com/__GITHUB_USERNAME__/__GITHUB_USERNAME__/issues/new?title=GAME+MOVE+6&body=Press+%22Submit+new+issue%22+to+place+X+on+Tile+%236+%28B3%29.+Amara+Minimax+AI+counters+in+~5+seconds!"><img src="./assets/game-cell-6.svg" width="88" height="88" alt="Tile 6 (B3)" /></a>
  <br />
  <a href="https://github.com/__GITHUB_USERNAME__/__GITHUB_USERNAME__/issues/new?title=GAME+MOVE+7&body=Press+%22Submit+new+issue%22+to+place+X+on+Tile+%237+%28C1%29.+Amara+Minimax+AI+counters+in+~5+seconds!"><img src="./assets/game-cell-7.svg" width="88" height="88" alt="Tile 7 (C1)" /></a>&nbsp;&nbsp;
  <a href="https://github.com/__GITHUB_USERNAME__/__GITHUB_USERNAME__/issues/new?title=GAME+MOVE+8&body=Press+%22Submit+new+issue%22+to+place+X+on+Tile+%238+%28C2%29.+Amara+Minimax+AI+counters+in+~5+seconds!"><img src="./assets/game-cell-8.svg" width="88" height="88" alt="Tile 8 (C2)" /></a>&nbsp;&nbsp;
  <a href="https://github.com/__GITHUB_USERNAME__/__GITHUB_USERNAME__/issues/new?title=GAME+MOVE+9&body=Press+%22Submit+new+issue%22+to+place+X+on+Tile+%239+%28C3%29.+Amara+Minimax+AI+counters+in+~5+seconds!"><img src="./assets/game-cell-9.svg" width="88" height="88" alt="Tile 9 (C3)" /></a>
  <br />
  <a href="https://github.com/__GITHUB_USERNAME__/__GITHUB_USERNAME__/issues/new?title=GAME+RESET&body=Press+%22Submit+new+issue%22+to+reset+the+holographic+game+board+for+a+fresh+round!"><img src="./assets/btn-game-reset.svg" height="32" alt="Reset Holographic Board" /></a>
</p>

<!-- 5. INTERACTIVE ARENA #2: 1-CLICK LIVE SKILL ENDORSEMENTS -->
<img src="./assets/endorsements.svg" width="100%" alt="Live Peer & Recruiter Skill Endorsements" />

<p align="center">
  <a href="https://github.com/__GITHUB_USERNAME__/__GITHUB_USERNAME__/issues/new?title=ENDORSE+DOTNET&body=Press+%22Submit+new+issue%22+to+add+your+verified+%2B1+endorsement+for+.NET+10+%26+Distributed+Architecture!"><img src="./assets/btn-vote-dotnet.svg" width="23.5%" alt="Endorse .NET 10 & Distributed Architecture" /></a>
  <a href="https://github.com/__GITHUB_USERNAME__/__GITHUB_USERNAME__/issues/new?title=ENDORSE+AR&body=Press+%22Submit+new+issue%22+to+add+your+verified+%2B1+endorsement+for+Spatial+AR%2FXR+%26+Unity!"><img src="./assets/btn-vote-ar.svg" width="23.5%" alt="Endorse Spatial AR/XR & Unity" /></a>
  <a href="https://github.com/__GITHUB_USERNAME__/__GITHUB_USERNAME__/issues/new?title=ENDORSE+CLEAN&body=Press+%22Submit+new+issue%22+to+add+your+verified+%2B1+endorsement+for+Clean+Architecture+%26+Security!"><img src="./assets/btn-vote-clean.svg" width="23.5%" alt="Endorse Clean Code & Security" /></a>
  <a href="https://github.com/__GITHUB_USERNAME__/__GITHUB_USERNAME__/issues/new?title=ENDORSE+LEAD&body=Press+%22Submit+new+issue%22+to+add+your+verified+%2B1+endorsement+for+CTO+%26+Product+Impact!"><img src="./assets/btn-vote-lead.svg" width="23.5%" alt="Endorse CTO & Product Impact" /></a>
</p>

<!-- 6. SPATIAL CONTRIBUTION RADAR -->
<img src="./assets/activity-led.svg" width="100%" alt="12-Month Spatial Aurora Contribution Radar & Weekly Velocity Waveform" />

<!-- 7. INTERACTIVE ARENA #3: AMARA-CLI TERMINAL & HOLOGRAPHIC COMM-LOG -->
<img src="./assets/try-api.svg" width="100%" alt="amara-cli Interactive Command Console" />

<p align="center">
  <a href="https://github.com/__GITHUB_USERNAME__/__GITHUB_USERNAME__/issues/new?title=CLI+%2Ftelemetry&body=Press+%22Submit+new+issue%22+to+execute+%27amara+probe+--telemetry%27+and+receive+live+runtime+JSON."><img src="./assets/btn-get-status.svg" width="23.8%" alt="amara probe --telemetry" /></a>
  <a href="https://github.com/__GITHUB_USERNAME__/__GITHUB_USERNAME__/issues/new?title=CLI+%2Fbenchmark&body=Press+%22Submit+new+issue%22+to+execute+%27amara+benchmark+--suite%27+for+full+system+specs."><img src="./assets/btn-get-arch.svg" width="23.8%" alt="amara benchmark --suite" /></a>
  <a href="https://github.com/__GITHUB_USERNAME__/__GITHUB_USERNAME__/issues/new?title=CLI+%2Fmatch&body=Press+%22Submit+new+issue%22+to+execute+%27amara+match+--recruiter%27+for+role+fit+and+fast-track+contact."><img src="./assets/btn-get-hire.svg" width="23.8%" alt="amara match --recruiter" /></a>
  <a href="https://github.com/__GITHUB_USERNAME__/__GITHUB_USERNAME__/issues/new?title=CLI+%2Ftransmit&body=Write+a+short+one-line+transmission+below+and+press+%22Submit+new+issue%22+to+appear+live+on+the+Holographic+Comm-Log!%0A%0AAwesome+Spatial+HUD+and+.NET+10+architecture!"><img src="./assets/btn-post-guestbook.svg" width="23.8%" alt="amara transmit --wall" /></a>
</p>

<img src="./assets/guestbook.svg" width="100%" alt="Holographic Comm-Log — Live Visitor Transmissions" />

<!-- 8. CLOSING HANDSHAKE -->
<a href="mailto:amirdeveloper1383@gmail.com">
  <img src="./assets/cta.svg" width="100%" alt="Let's Engineer Something Extraordinary Together — amirdeveloper1383@gmail.com" />
</a>

</div>

<details>
<summary><strong>📄 Plain-text ATS Resume &amp; Quick-Copy Contact Info (Recruiter Friendly)</strong></summary>

<br />

### Amirhosein Rabei
**CTO & Lead Developer @ Anatomyar · Senior Software Engineer @ Hummin Robotic Co · .NET 10 & Spatial AR/XR Architect**

- **Email:** [amirdeveloper1383@gmail.com](mailto:amirdeveloper1383@gmail.com)
- **LinkedIn:** [linkedin.com/in/amirhosein-rabei-10b53223b](https://www.linkedin.com/in/amirhosein-rabei-10b53223b)
- **Availability:** Open to Backend / .NET, Unity AR/XR & Technical Leadership roles (Iran Hybrid/On-site & International Remote)

#### Open-Source Distributed Systems (.NET 10 + Clean Architecture)
1. **[Amara Gateway](https://github.com/__GITHUB_USERNAME__/amara-gateway)** — Multi-tenant API Gateway & Control Plane on ASP.NET Core 10, Microsoft YARP 2.2, PostgreSQL 17, Redis 7 Lua rate limiters, constant-time HMAC-SHA256 keys, SSRF guard & React 18 sandbox (*34 passing tests*).
2. **[Amara DB Monitoring & Performance Analyzer](https://github.com/__GITHUB_USERNAME__/amara-database-monitoring-performance-analyzer)** — Observability & query forensics for PostgreSQL (`pg_stat_*`) & SQL Server (`sys.dm_*`) with `SemaphoreSlim(8)` probes, AES-256-GCM encryption, query fingerprinting & plan explainer (*22 passing tests*).
3. **[Amara SaaS Management System](https://github.com/__GITHUB_USERNAME__/amara-saas-management-system)** — Multi-tenant subscription lifecycle state machine, day-accurate proration, idempotent invoicing, signed webhooks, OpenTelemetry & React 18 + TypeScript 5 (*36 passing tests*).

#### Production Experience & Honors
- **CTO & Lead Developer · Anatomyar** *(Nov 2021 – Present)* — **130,000+ students**, **14,000+ teachers**, **1,200+ schools**. Unity/C# + custom AI/CV AR engine (5 offline Android/iOS/VR/smart-board editions) + ASP.NET Core & SQL Server backend (Ministry Grade-1 accredited).
- **Senior Software Engineer · Hummin Robotic Co** *(Jul 2026 – Present)* — Building **Telesk Studio** visual robotics programming platform extending Scratch's engine.
- **Awards:** **UNESCO Outstanding Achievement Award** *(2nd National e-Learning Prize, Feb 2025)* · **Bu-Ali Sina 2nd + Special Innovation** *(Nov 2024)* · **Sharif Univ. Superior Tech Award** *(Apr 2024)* · **Sheikh-ol-Raees 1st Place** *(Nov 2023)*.

</details>
