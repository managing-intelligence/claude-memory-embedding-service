---
name: Claude Control Plane Architecture
description: Complete unified operating system for managing multiple Claude instances with persistent hierarchical memory
type: project
---

# Claude Control Plane Architecture

**Status:** Active System (Discovered 2026-04-11)  
**Location:** `C:\Users\danch\Documents\Claude-Control-Plane\` (Obsidian Vault)

## Core Vision

A unified environment where any Claude instance (CLI, Desktop, Cowork) can access shared memory, tools (skills), agents, and project contexts. Context persists across sessions and all instances work with the same knowledge base.

## System Components

### 1. Three-Tier Memory Architecture

**Tier 1: Session-Specific**
- Temporary conversation context
- Lost at session end
- Useful for immediate task work

**Tier 2: Project Memory** (`.claude/` directories)
- Persistent project-level context
- Location: Each project's `.claude/` subdirectory
- Contains: CLAUDE.md, project-specific docs, learnings, state

**Tier 3: Global/Shared Memory** (`C:\Users\danch\.claude\memory\`)
- Available to ALL Claude instances across ALL projects
- Persistent across sessions
- Contains:
  - PERSONAL.md (working style, preferences)
  - GLOSSARY.md (terminology, conventions)
  - DECISIONS.md (10+ major system decisions)
  - LEARNINGS.md (cross-project patterns, insights)

### 2. Three Claude Environments

**CLI (Terminal)**
- Command-line interface
- Best for: scripting, automation, headless operations
- Config: `C:\Users\danch\.claude\`
- Access: Full to Tier 3, Tier 2 if in project directory

**Desktop (GUI)**
- Native application with visual interface
- Best for: interactive development, long-form work
- Config: Shared with CLI at `C:\Users\danch\.claude\`
- Access: Full to Tier 3 and Tier 2

**Cowork Mode**
- Desktop integration layer
- Best for: complex workflows, file management, system automation
- Config: In AppData with project-level access
- Access: Full to all tiers, excellent for syncing

### 3. Skills Library (70+ Skills)

**Global Skills:** `C:\Users\danch\.claude\skills\` (10 files)
- GSD Framework
- QC Gate & compliance tools
- Other core utilities

**Project Skills:** `C:\Users\danch\Documents\docker_projects\.claude\skills-main\` (60+ files)

**Categories:**
- Document Processing: PDF, PPTX, XLSX, DOCX
- API Integration: Claude API (Python, TypeScript, Go, Java, Ruby, PHP, C#), Agent SDK
- Creative & Design: Algorithmic Art, Canvas Design, Frontend Design, Theme Factory
- Enterprise: Doc Co-authoring, Internal Communications, Brand Guidelines
- Developer Tools: Skill Creator, MCP Builder, GSD Framework, Web Artifacts Builder
- Testing & Quality: Webapp Testing, Slack GIF Creator, QC Gate

**Key Feature:** Skills can invoke other skills and are linked through the Integration Guide

### 4. Custom Agents (3 Total)

**Completion-Auditor** (`C:\Users\danch\.claude\agents\completion-auditor.md`)
- Audits task completion quality
- Verifies deliverables meet criteria
- Can chain to other agents

**Truth-Checker** (`C:\Users\danch\.claude\agents\truth-checker.md`)
- Validates facts and claims
- Cross-references against sources
- Often invoked by Completion-Auditor

**Verification-Checker** (`C:\Users\danch\.claude\agents\verification-checker.md`)
- Multi-pass verification (syntax, content, reference, compliance)
- Generates detailed verification reports

### 5. Project Inventory (23+ Projects)

**Critical (Live):**
- **crypto-league-v2** - Live trading system on Kraken exchange with 11+ microservices, real capital at risk
- Memory: 50+ phase-specific files (p31-p164)

**Active Infrastructure:**
- NanoClaw_DockerManager
- OpenClaw (mission control)
- PicoClaw (lightweight interface)
- paperclip (document processing)

**Experimental/Research:**
- TekAiBrain (AI brain architecture with reflection logs)
- crypto_arena (testing ground)
- Local_LLM (local model infrastructure)
- ManagingIntellegance (AI management)

### 6. Integration Framework

**The Obsidian Vault** serves as the central hub:
- Tier 0: Central documentation hub (`Claude-Control-Plane/` vault)
- Indexes and links to all agents, skills, projects
- Documents all .claude directories and their contents
- Provides navigation between all systems

**Key Documents:**
- INDEX.md - Navigation hub
- 01-Environment-Overview.md - The three environments
- 04-Unified-Memory-System.md - Memory architecture
- 09-Integration-Guide.md - How everything links together
- 11-Skills-Library.md - Catalog of 70+ skills
- 10-Agent-Registry.md - Catalog of 3 agents
- 09-System-Wide-Project-Registry.md - Inventory of 23+ projects

## How It Works

1. **Start Session** → Claude loads Tier 3 memory automatically (PERSONAL, GLOSSARY, DECISIONS)
2. **Work in Project** → Also loads Tier 2 (project's .claude/CLAUDE.md)
3. **Execute with Tools** → Can invoke any of 70+ skills
4. **Use Agents** → Can trigger QC/verification agents that access all tiers
5. **Learn & Update** → Write new patterns to Tier 3 or Tier 2 as appropriate
6. **Switch Environments** → Move between CLI/Desktop/Cowork with full context preserved

## Key Design Principles

1. **No Duplication** - Store once, link from multiple places
2. **Hierarchical Authority** - More specific tiers override general ones
3. **Persistent Context** - Memory outlives sessions
4. **Environment Agnostic** - Same knowledge in CLI, Desktop, Cowork
5. **Discoverable** - Everything indexed and catalogued
6. **Linkable** - Obsidian wiki links connect related items

## Current Implementation Status

✅ Completed:
- Tier 3 memory system architecture
- All 70+ skills catalogued and documented
- All 3 agents defined
- Integration framework designed
- Obsidian vault with 22+ navigation documents
- Project registry with 23+ projects
- CLI environment mapped
- Global autonomy policy in place (CLAUDE.md)

⏳ In Progress/Pending:
- Tier 3 memory files (PERSONAL.md, GLOSSARY.md, DECISIONS.md, LEARNINGS.md)
- Tier 2 memory in remaining projects
- Desktop environment mapping
- Cowork environment automation
- KPI dashboard
- Maintenance schedule

## Quick Access

- **Vault Root:** `C:\Users\danch\Documents\Claude-Control-Plane\`
- **Global Memory:** `C:\Users\danch\.claude\memory\`
- **Global Skills:** `C:\Users\danch\.claude\skills\`
- **Global Agents:** `C:\Users\danch\.claude\agents\`
- **Project Skills:** `C:\Users\danch\Documents\docker_projects\.claude\skills-main\`
- **Obsidian Entry Point:** `INDEX.md` or `00-START-HERE.md`

## Critical Note: crypto-league-v2

The trading system has **real capital trading live on Kraken exchange**. The memory system includes extensive P&L tracking, risk management (RiskGate), and 150+ phase-specific learnings. Safe for autonomous operation with proper safeguards in place.
