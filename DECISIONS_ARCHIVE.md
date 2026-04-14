---
name: Archived & Pending Decisions
description: Historical decisions and decisions pending specification
type: reference
created: 2026-04-12
---

# Archived & Pending Decisions

**Purpose:** This archive contains decisions that are less frequently used or still pending. Critical decisions that guide daily work are in `DECISIONS.md`.

---

## Pending Decisions (Awaiting Specification)

### A. KPI & Metrics Framework
**Status:** 🟡 Pending specification → **RESOLVED 2026-04-12**

**Decision:** Implemented 30+ KPI framework across 6 weighted categories.

**What This Means:**
- Infrastructure (30%): Service uptime, MTTR, deployment success, crash frequency
- Data Integrity (20%): Backup success, RTO, RPO, corruption incidents
- Performance (20%): CPU/memory/disk/network utilization
- Security (15%): Config drift, policy violations, credential age
- Trading System (10%): Uptime, P&L consistency, fill rate
- Operations (5%): Response time, briefing completion, health score

**Implementation:** See `C:\Users\danch\.claude\agents\cs-team\team-kpis.md`

**Related:** Daily briefing process measures all KPIs at 06:00 UTC

---

### B. Maintenance & Cleanup Schedule
**Status:** 🟡 Pending specification

**Questions to answer:**
- How often to run full discovery? (Monthly? Quarterly?)
- How to handle archived projects? (Delete? Archive?)
- Cache cleanup policy? (Size limits? Age limits?)
- Backup retention? (Daily? Weekly? How long to keep?)

**Decision Expected By:** 2026-05-15

**Related:** Project Inventory & Discovery decision

---

### C. Multi-User Considerations
**Status:** 🟡 Pending specification

**Questions to answer:**
- Will other people access this system? (Now? Future?)
- If yes, what permissions? (Read-only? Write? Deploy?)
- Separate credentials per person?
- Audit logging requirements?

**Decision Expected By:** 2026-05-15

**Related:** Credential Management decision, Full Autonomy policy

---

## Historical Context (For Reference)

### Why These Decisions Were Made

The 10 core decisions in `DECISIONS.md` represent the foundational policies of the system:

1. **Full Autonomy** — Enables running scheduled tasks without manual delays
2. **Unified Memory** — Reduces context loss when switching environments
3. **Obsidian as Control Plane** — Single source of truth for documentation
4. **Docker-First Infrastructure** — Enables reproducibility and self-healing
5. **Live Trading with Real Capital** — Testing hypothesis at scale on Kraken
6. **Multi-Environment Consistency** — Same defaults across CLI/Desktop/Cowork
7. **Project Inventory & Discovery** — Prevents losing projects as count grows
8. **Git Safety (No Force-Push)** — Protects main branch from accidents
9. **Credential Management** — Prevents leakage of sensitive data
10. **Environment Safety** — Prevents deploying to wrong systems

These remain stable and guide all work.

---

## Decision Evolution Timeline

```
2026-03-25:  Full Autonomy Policy created
2026-04-11:  Unified Memory Architecture decided
2026-04-11:  Obsidian Vault as Control Plane decided
2026-04-11:  Multi-Environment Consistency decided
2026-04-11:  Project Inventory & Discovery decided
[Implicit]:  Docker-First Infrastructure
[Implicit]:  Live Trading with Real Capital
[Core]:      Git Safety (No Force-Push)
[Core]:      Credential Management
[Core]:      Environment Safety
2026-04-12:  KPI & Metrics Framework → RESOLVED
```

---

## Related Files

- See **DECISIONS.md** for the 10 critical decisions
- See **PERSONAL.md** for working style
- See **GLOSSARY.md** for terminology
- See **team-kpis.md** for KPI definitions
