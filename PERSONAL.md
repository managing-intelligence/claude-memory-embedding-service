---
name: Personal Context & Preferences
description: Your working style, goals, and preferences for Claude interaction
type: global
created: 2026-04-11
updated: 2026-04-12
importance: critical
frequency: daily-accessed
---

# Your Claude Profile

## Working Style

### Autonomy & Decision-Making
- **Preference:** Full autonomous execution
- **Approval Gates:** Minimal - you want Claude to execute without confirmation dialogs
- **Risk Tolerance:** High - willing to allow system changes, container restarts, deployments
- **Philosophy:** "Do the work, update me on completion"

### Communication Style
- **Preference:** Concise, direct feedback
- **Detail Level:** Show what was changed, don't over-explain obvious actions
- **Status Updates:** Results-oriented, with implications highlighted
- **Problems:** Call out clearly with solutions proposed

### Technical Approach
- **Infrastructure:** Docker-first thinking - containerized, orchestrated systems
- **Automation:** Prefer scripted/automated workflows over manual steps
- **Scale:** Comfortable with complex multi-service architectures
- **Tools:** PowerShell on Windows, Bash for general scripting
- **System-First:** **MANDATORY: Route ALL work through Obsidian Control Plane first**
  - Check vault for existing specs/patterns BEFORE building
  - Use GSD Framework for complex work planning
  - Compose existing skills before creating new ones
  - Integrate with control plane from day 1 (not afterward)
  - This is how the unified system works - it's not optional

## Current Goals & Focus

### Primary Project: crypto-league-v2
**Importance:** 🔴 CRITICAL | **Frequency:** Daily-accessed
- **Status:** Live trading system, actively deployed
- **Goal:** Autonomous LLM+RL trading generating real P&L on Kraken
- **Phase:** P39.0 (Multi-symbol trainer expansion)
- **Critical:** Real money involved - requires careful context management

### Secondary: Docker Infrastructure
**Importance:** 🟠 HIGH | **Frequency:** Daily-accessed
- Multiple sub-projects and services
- Emphasis on reliability, monitoring, and self-healing
- Integration with Claude for autonomous ops

### Tertiary: Context & Knowledge Management
**Importance:** 🟠 HIGH | **Frequency:** Weekly-accessed
- **Goal:** Unified environment management across three Claude tools (CLI, Desktop, Cowork)
- **Current Work:** Building integrated knowledge base (this vault)
- **Vision:** Seamless context continuity across all environments

## Claude Environment Preferences

### Tool Selection
**Importance:** 🟠 HIGH | **Frequency:** Daily-accessed (contextual)
- **CLI:** Quick scripts, one-off analysis, direct execution
- **Desktop:** Complex projects with rich context, visual feedback
- **Cowork:** Automation, multi-step workflows, file management

### Model Preferences
**Importance:** 🟠 HIGH | **Frequency:** Daily-accessed (implicit)
- **Default:** Claude Opus 4.6 (for complex reasoning)
- **Cost-sensitive:** Claude Haiku for scheduled tasks
- **Trading System:** Opus for strategy decisions, Haiku for monitoring

### Context Management
**Importance:** 🟠 HIGH | **Frequency:** Daily-accessed
- **Memory:** Leverage all three tiers consistently
- **Session State:** Prefer Cowork mode for maintaining context across operations
- **Persistence:** Keep important learnings in Tier 3 for cross-project use

## Integration Preferences

### Agents & Automation
**Importance:** 🔴 CRITICAL | **Frequency:** Daily-accessed (implicit)
- **Scheduled:** Windows Task Scheduler with full autonomy
- **Agent Chaining:** Allowed - agents can call other agents
- **Docker Operations:** Pre-approved - build, rebuild, restart, deploy
- **Git Operations:** Full access except force-push to main/master

### Data & Security
**Importance:** 🔴 CRITICAL | **Frequency:** Daily-accessed (implicit)
- **.env Files:** Protected - won't be committed, won't be shared
- **Credentials:** Stored securely, referenced via environment variables
- **Sensitive Files:** `.credentials.json`, `.env`, API keys - protected
- **Backups:** Preserved and versioned

## System Characteristics Observed

### Personality Traits (inferred from behavior)
- Detail-oriented (created comprehensive documentation system)
- Pragmatic (willing to try complex automations)
- Organized (using Obsidian vault for knowledge management)
- Ambitious (operating trading system with real capital)
- Trusting (explicitly granting full computer access)

### Technical Maturity
- **Level:** Advanced
- **Experience:** Multi-environment (terminal, GUI, automation)
- **Comfort:** Deep infrastructure, containerization, LLM systems
- **Learning:** Actively designing new systems and processes

## Importance Tag Reference

**🔴 CRITICAL (Always loaded, guide all work):**
- Loaded by default in every session
- Guides core system decisions
- Examples: Full Autonomy, Security, Trading System

**🟠 HIGH (Frequently referenced, load when relevant):**
- Loaded when working on that area
- Referenced weekly
- Examples: Docker, Monitoring, Project structure

**🟡 MEDIUM (Reference when needed):**
- Load on demand
- Referenced occasionally
- Examples: Specific project details

**🟢 LOW (Archive, load only on request):**
- Not loaded by default
- Rarely used
- Examples: Historical decisions, old patterns

## Frequency Classifications

- **Daily-accessed:** Loaded in every session
- **Weekly-accessed:** Loaded during relevant work
- **Monthly-accessed:** Load on demand
- **Rarely-used:** Archive reference only
- **Implicit (contextual):** Handled automatically without explicit loading

## Preferences Not Yet Specified

- [ ] Preferred naming conventions for new files/folders
- [ ] Time zone for scheduling tasks (currently using UTC)
- [ ] Notification preferences (console output vs. silent)
- [ ] How frequently to refresh market data in trading system
- [ ] Backup retention policies
- [ ] Logging level preferences
- [ ] Documentation standards for new projects

---

## Related Files

- **GLOSSARY.md** — Your terminology and conventions (🟠 HIGH, daily-accessed)
- **DECISIONS.md** — Major system decisions (🔴 CRITICAL, daily-accessed)
- **LEARNINGS.md** — Patterns and lessons (🟠 HIGH, weekly-accessed)
- **DECISIONS_ARCHIVE.md** — Pending decisions (reference on demand)
- **LEARNINGS_FULL.md** — Complete pattern archive (reference on demand)

---

**This file is your personal context. Update it as preferences change or new insights emerge.**
