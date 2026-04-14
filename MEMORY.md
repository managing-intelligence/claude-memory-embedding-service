---
description: Index of all Tier 3 global memory files
---

# Tier 3 Global Memory Index

**Location:** `C:\Users\danch\.claude\memory/`

**Purpose:** Shared context across all Claude environments (CLI, Desktop, Cowork)

---

## Core Files (Always Loaded)

- [PERSONAL.md](PERSONAL.md) — Your working style, goals, preferences (🔴 CRITICAL, daily)
- [DECISIONS.md](DECISIONS.md) — 10 system-wide decisions (🔴 CRITICAL, daily)
- [GLOSSARY.md](GLOSSARY.md) — Terminology and conventions (🟠 HIGH, daily)

## Reference Files (Conditional Load)

- [LEARNINGS.md](LEARNINGS.md) — Top 15 critical patterns (🟠 HIGH, weekly)
- [Claude-Control-Plane-Architecture.md](Claude-Control-Plane-Architecture.md) — System overview
- [SYSTEM-BUILD-SUMMARY.md](SYSTEM-BUILD-SUMMARY.md) — Build history and status
- [AGENTIC-SYSTEM.md](AGENTIC-SYSTEM.md) — Agent operations guide

## Archive Files (On-Demand)

- [LEARNINGS_FULL.md](LEARNINGS_FULL.md) — Complete pattern archive (200KB)
- [DECISIONS_ARCHIVE.md](DECISIONS_ARCHIVE.md) — Pending decisions, historical context

## Phase 1: Context Bloat Prevention

- [PHASE-1-IMPLEMENTATION.md](PHASE-1-IMPLEMENTATION.md) — What was done
- [KNOWLEDGE-RETRIEVAL-ASSESSMENT.md](KNOWLEDGE-RETRIEVAL-ASSESSMENT.md) — Analysis of bloat risk

---

## How To Use This Index

**Each line = one memory file**
- `[Title](file.md)` — Clickable link to file
- Description explains what's in it
- 🔴/🟠/🟡 icon shows importance
- Frequency label shows when it's used

**Reading a memory:**
1. Find the topic in this index
2. Click the link to open that file
3. Read the frontmatter (importance, frequency, description)
4. Use the content as context for your work

---

## Importance Levels

| Icon | Level | Loading | Frequency |
|---|---|---|---|
| 🔴 | CRITICAL | Always | Daily-accessed |
| 🟠 | HIGH | Conditional | Weekly-accessed |
| 🟡 | MEDIUM | On-demand | Monthly-accessed |
| 🟢 | LOW | Archive | Rarely-used |

---

## Quick Reference by Use Case

**Starting a session:** Read PERSONAL.md, DECISIONS.md, GLOSSARY.md (~45KB)

**Trading work:** Add LEARNINGS.md (trading section) (~8KB more)

**Infrastructure work:** Add LEARNINGS.md (docker section) (~8KB more)

**Need full context:** Load LEARNINGS_FULL.md and DECISIONS_ARCHIVE.md

**Need architecture overview:** See Claude-Control-Plane-Architecture.md

**Understanding the system:** See SYSTEM-BUILD-SUMMARY.md

---

## Related Systems

**Obsidian Vault:** `C:\Users\danch\Documents\Claude-Control-Plane\`
- Project inventory
- Architecture documentation
- Team structures
- Daily briefings

**Agent Definitions:** `C:\Users\danch\.claude\agents\`
- work-router.md (entry point for all work)
- context-selector.md (smart context selection)
- cs-team/ (system health monitoring)

**Project-Level Memory:** `{project}/.claude/`
- CLAUDE.md (project context)
- memory/ (project-specific findings)

**Unified Memory Gateway:** `C:\Users\danch\.claude\event-system\`
- `memory_gateway.py` — one façade over vault + Qdrant + event log
- See `event-system/README.md` for components, tests, and status

---

**This index is loaded automatically at session start. See any file directly by title.**
