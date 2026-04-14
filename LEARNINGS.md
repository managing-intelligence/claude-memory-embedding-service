---
name: Learnings & Patterns
description: Top 15 critical patterns (summary). For complete archive see LEARNINGS_FULL.md
type: global
created: 2026-04-11
updated: 2026-04-12
importance: high
frequency: weekly-accessed
---

# Top 15 Critical Patterns (Summary)

**Full Archive:** For all ~50+ patterns documented, see [[LEARNINGS_FULL.md|LEARNINGS_FULL]] (detailed reference).

---

# Cross-Project Patterns & Insights

## Trading System (crypto-league-v2) Patterns

### What Works ✅
- **LLM Ensemble Approach:** Multiple models voting on decisions outperforms single model
- **Market-Driven Activity:** Reacting to actual market activity (not clock-based) produces better results
- **Risk-First Design:** RiskGate enforcing position limits prevents cascading losses
- **Container-Based Deployment:** Docker self-healing keeps services running autonomously
- **Kraken API Integration:** WebSocket for live data, REST for trading orders

### Lessons Learned 📚
1. **Phase-Based Development:** Phases P0-P39 suggest iterative refinement. Each phase should have clear improvements.
2. **Monitoring is Critical:** Prometheus/Grafana setup indicates need for real-time visibility
3. **Autonomous Operation is Essential:** System only works if it can trade without manual intervention
4. **API Reliability Matters:** Kraken API status can be make-or-break for trading

### Challenges to Watch ⚠️
- Market regime changes can invalidate historical training
- Slippage increases during high-volume periods
- API rate limits can throttle order placement
- Database growth from parquet files needs management

---

## Docker & Infrastructure Patterns

### What Works ✅
- **Multi-Container Orchestration:** docker-compose handles complexity well
- **Named Volumes:** Persistent storage that survives container restarts
- **Environment-Based Configuration:** .env files allow easy switching between modes
- **Separate Services:** Each concern (trading, monitoring, data) in its own container

### Lessons Learned 📚
1. **Self-Healing is Important:** Restart policies prevent manual intervention
2. **Monitoring Stack is Essential:** Prometheus + Grafana for visibility
3. **Clear Service Boundaries:** Each service has one primary responsibility
4. **Version Management:** Important for reproducibility

### Anti-Patterns to Avoid ❌
- Running everything in one container (too tightly coupled)
- Hardcoding configuration in images (defeats portability)
- Skipping local testing before production deployment
- Ignoring container logs during troubleshooting

---

## Knowledge Management Patterns (This Vault)

### What Works ✅
- **Obsidian Vault Structure:** Central location with linking prevents information scatter
- **Tier-Based Memory:** Three tiers address different scopes (session/project/global)
- **README Files at Each Level:** Quick reference without deep diving
- **Cross-References:** Linking related documents improves discoverability

### Lessons Learned 📚
1. **Start with Discovery:** Understanding existing system before building documentation
2. **Template-Based Approach:** Templates for projects/processes reduce documentation burden
3. **Living Documents:** Regular updates keep docs relevant
4. **Bidirectional Linking:** Helps find related information

---

## Project Organization Patterns

### What Works ✅
- **Umbrella Projects:** docker_projects container for related services
- **Clear Naming:** Hyphenated lowercase for folders, descriptive for services
- **Consistent Structure:** Each project has similar organization (.claude/, src/, docs/)
- **Separate Concerns:** Configuration, code, documentation kept apart

### Lessons Learned 📚
1. **Project Sprawl:** Without inventory, easy to lose track of projects
2. **Version Tracking:** Need clear way to know which version is deployed
3. **Documentation Lag:** Docs often outdated unless actively maintained
4. **Context Loss:** Context easily lost when switching between projects

---

## Automation & Agent Patterns

### What Works ✅
- **Scheduled Autonomy:** Windows Task Scheduler with full agent autonomy works well
- **Clear Agent Roles:** Each agent has specific responsibility
- **Logging Results:** Agent outputs logged to files for review
- **Error Recovery:** Pre-commit hooks catch some issues before deployment

### Lessons Learned 📚
1. **Agent Chaining:** Agents invoking other agents useful for complex workflows
2. **Pre-Deployment Testing:** Prevents failures in production
3. **Result Tracking:** Need to know what agents did and when
4. **Clear Success Criteria:** Agents should know what success looks like

### Cautions ⚠️
- Autonomous agents can cause unexpected side effects
- Good logging and monitoring are non-negotiable
- Need clear rollback procedures for failures
- Require human oversight of critical operations

---

## Configuration & Settings Patterns

### What Works ✅
- **Environment Variables:** .env files provide flexibility
- **Multiple Settings Levels:** Global (Tier 3) + Project (Tier 2) + Session (Tier 1)
- **Override Hierarchy:** Specific overrides general
- **Default + Custom:** Sensible defaults with override capability

### Lessons Learned 📚
1. **Config as Code:** Configuration should be versioned and trackable
2. **Secrets Separate:** Never mix secrets with regular config
3. **Environment Detection:** System should know which environment it's in
4. **Documentation:** Config options need clear explanation

---

## Development Workflow Patterns

### What Works ✅
- **Phase-Based Releases:** P0, P1, P2... provides clear versioning
- **Testing Before Deploy:** Pre-commit hooks + CI/CD prevent bad changes
- **Separate Branches:** Development branches for features
- **Git History:** Important for understanding changes over time

### Lessons Learned 📚
1. **Commit Messages Matter:** Good messages make history readable
2. **Atomic Commits:** Each commit should be logically complete
3. **Review Process:** Even autonomous agents benefit from change review
4. **Tagging Releases:** Important for reproducing issues

---

## System Reliability Patterns

### What Works ✅
- **Self-Healing:** Docker restart policies for resilience
- **Monitoring:** Prometheus metrics provide visibility
- **Backup Strategy:** Data persistence in volumes
- **Graceful Degradation:** System continues even if some components fail

### Lessons Learned 📚
1. **MTTF vs MTTR:** Focus on mean-time-to-recovery more than preventing failures
2. **Circuit Breakers:** Risk gates prevent cascading failures
3. **Alerting:** Need to know when things go wrong
4. **Incident Postmortems:** Learn from failures

---

## Cross-Environment Insights

### Unified Memory Benefits
1. **Reduced Context-Switching Cost:** Shared Tier 3 memory means less ramp-up
2. **Consistent Behavior:** Same context produces same decisions
3. **Knowledge Persistence:** Learnings persist across sessions
4. **Scaling Capability:** Can handle more projects without losing context

### Environment Selection Patterns
- **CLI Best For:** Quick tests, one-off commands, rapid iteration
- **Desktop Best For:** Complex projects needing rich context
- **Cowork Best For:** Automation, multi-step workflows, file operations

---

## Things To Monitor Going Forward

### Technical
- [ ] Kraken API reliability and rate limits
- [ ] Docker container resource usage
- [ ] Database growth (parquet files)
- [ ] Cache hit rates and effectiveness

### Operational
- [ ] Agent success/failure rates
- [ ] Average response times
- [ ] Memory usage across systems
- [ ] Configuration consistency

### Knowledge
- [ ] Documentation currency (is it up-to-date?)
- [ ] Glossary completeness (new terms added?)
- [ ] Decision effectiveness (are decisions still valid?)
- [ ] Project inventory accuracy (any projects missing?)

---

## Pattern Importance Classification

**Daily-Use Patterns (Auto-loaded):**
- LLM Ensemble Approach
- RiskGate & Risk-First Design
- Container-Based Deployment
- Docker Self-Healing
- Multi-Container Orchestration

**Weekly-Use Patterns (Readily accessible):**
- Market-Driven Activity
- Phase-Based Development
- Monitoring & Observability
- Autonomous Operation
- Configuration Management
- Tier-Based Memory

**Reference Patterns (Load on demand):**
- Detailed anti-patterns
- Historical learnings
- Archive of older experiments
- (See LEARNINGS_FULL.md for complete list)

---

## Related Files

- **LEARNINGS_FULL.md** — Complete archive of all patterns (detailed reference)
- **DECISIONS.md** — Major system decisions
- **PERSONAL.md** — Your working style
- **GLOSSARY.md** — Terminology
