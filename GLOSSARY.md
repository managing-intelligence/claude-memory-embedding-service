---
name: Glossary & Terminology
description: Terms, abbreviations, and conventions you use in your projects
type: global
created: 2026-04-11
---

# Your Terminology & Conventions

## Project Names & Abbreviations

### Docker Projects Ecosystem
- **docker_projects** — Umbrella folder containing all Docker-based sub-projects
- **crypto-league** / **crypto-league-v2** — LLM+RL autonomous trading system targeting Kraken
- **NanoClaw** — Docker management tool/service
- **OpenClaw** — Orchestration platform
  - **mission-control** — Central command service for OpenClaw
- **paperclip** — Docker-based project (purpose: TBD)
- **PicoClaw** — Lightweight Docker service/tool
- **claude_stuff** — Experimental Claude integrations and utilities

### Environment Tools
- **CLI** — Claude Code Terminal interface (`~/.claude`)
- **Desktop** — Claude Code Desktop GUI application
- **Cowork** — Claude desktop automation/integration mode
- **Vault** — Obsidian knowledge management system

## Technical Terminology

### Trading System (crypto-league-v2)
- **P0-P39** — Development phases (P0 = initial, P39 = current)
- **MetaStrategist** — High-level strategy synthesis agent
- **MarketStrategist** — Market analysis and signal generation
- **Lighthouse** — Risk management and ensemble voting
- **RiskGate** — Position limit and circuit breaker enforcement
- **Kraken** — Cryptocurrency exchange API target
- **Paper Trading** — Simulated trading mode (testing before live)
- **Live Trading** — Real capital deployment
- **LLM Ensemble** — Multiple LLMs voting on decisions
- **RL Agent** — Reinforcement Learning agent (if available)
- **Fills** — Completed trades recorded in system

### Docker & Infrastructure
- **docker-compose** — Multi-container orchestration
- **Service** — Individual Docker container running as a microservice
- **Volume** — Persistent storage for containers
- **Registry** — Container image storage/repository
- **Rebuild** — docker-compose build --no-cache
- **Deploy** — docker-compose up -d (start services)
- **Self-healing** — Docker restart policies (auto-restart on crash)

### Configuration & Memory
- **.claude** — Configuration directory for a project (Tier 2 Memory)
- **CLAUDE.md** — Project context file (required in each .claude directory)
- **Tier 1** — Session-specific context (temporary)
- **Tier 2** — Project memory (.claude directories)
- **Tier 3** — Global/shared memory (C:\Users\danch\.claude\memory\)
- **PERSONAL.md** — Your preferences and style (Tier 3)
- **GLOSSARY.md** — This file - terminology (Tier 3)

## Naming Conventions

### File & Folder Structure
```
project-name/              # Project root - lowercase with hyphens
├── .claude/               # Claude configuration directory
│   ├── CLAUDE.md          # Required project context file
│   ├── memory/            # Project-level memory (Tier 2)
│   └── [subdirectories]   # Project-specific configs
├── src/                   # Source code
├── docs/                  # Documentation
├── .env                   # Environment variables (DO NOT COMMIT)
└── docker-compose.yml     # Docker orchestration
```

### Variable Naming
- `UPPERCASE_WITH_UNDERSCORES` — Environment variables
- `camelCase` — JavaScript/JSON variables
- `snake_case` — Python variables
- `kebab-case` — File and folder names

### File Naming
- `README.md` — Main project documentation
- `CLAUDE.md` — Claude context (required for .claude directories)
- `setup.sh` / `setup.ps1` — Initialization scripts
- `.env` — Environment variables (keep confidential)
- `.env.example` — Template for .env (can be committed)

## Communication Conventions

### Status Indicators
- ✅ — Complete, working, verified
- 🟡 — In progress, needs attention
- 🔴 — Critical, blocked, not working
- ⏳ — Planned, pending
- ❌ — Not applicable, declined, not done

### Phase Notation
- **P0, P1, P2...** — Development phases for crypto-league-v2
- **Sprint** — Time-boxed development period

### Time References
- When specifying dates, always use format: **YYYY-MM-DD HH:MM:SS** (with timezone context)
- Example: "2026-04-11 14:30:00 UTC" or "This week" with clarification

## System-Specific Abbreviations

### Marketplace/Exchanges
- **Kraken** — Cryptocurrency exchange (primary integration)

### LLM Models
- **Opus** — Claude 3.5 Opus (default, complex reasoning)
- **Sonnet** — Claude 3.5 Sonnet (balanced)
- **Haiku** — Claude 3.5 Haiku (fast, lightweight)

### Command Conventions
- `claude <command>` — CLI command format
- `docker-compose <action>` — Docker command
- `powershell <script.ps1>` — Windows automation

## Code Style Preferences

Based on observed patterns:

### PowerShell
- Use `Write-Host` for output with color flags
- Use `Get-ChildItem` for directory listings (not `ls`)
- Use `-ErrorAction SilentlyContinue` for non-critical errors
- Comment with purpose, not what's obvious

### Bash/Shell
- Prefer standard bash over zsh-specific features
- Use functions for repeated logic
- Include error handling with `set -e`

### Python (assumed)
- Snake_case for functions and variables
- Type hints where helpful
- Docstrings for functions

## Decisions & Policies

### What NOT To Do
- ❌ Force-push to main/master branch (ever)
- ❌ Commit .env files or credentials
- ❌ Disable pre-commit hooks without reason
- ❌ Deploy to production without testing
- ❌ Manually modify database without backup

### What To Always Do
- ✅ Run tests before committing
- ✅ Update CLAUDE.md when project changes
- ✅ Document breaking changes
- ✅ Tag releases in git
- ✅ Back up database before migrations

---

## To Add

- [ ] Project-specific abbreviations (if any)
- [ ] Internal team/people nicknames
- [ ] Custom tool names or aliases
- [ ] Domain-specific jargon (finance, trading, etc.)

## Related Files

- See [[PERSONAL.md|PERSONAL]] for your preferences
- See [[DECISIONS.md|DECISIONS]] for system-wide decisions
- See [[LEARNINGS.md|LEARNINGS]] for patterns and lessons
