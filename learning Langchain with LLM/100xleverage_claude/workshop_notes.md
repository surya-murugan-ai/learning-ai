# 100x Engineering Workshop: Leveraging AI

## Core Philosophy

**The craft of Software Engineering hasn't changed at all. It is just a workflow upgrade.**

### Key Principles
- **spec-driven** • **parallel** • **patch-first**
- Ship faster without breaking quality
- 3 habits → 10× speed: specs • small diffs • CI gates

### Universal Mantra
> "ai-assisted ≠ ai-autopilot"
- Small diffs
- Tests first
- Rollback always

## Workshop Agenda
1. Code Gen
2. Code Review
3. DevOps Automation
4. AI-first lifecycle → hands-on building

---

## Claude Code Deep Dive

### Three Modes

#### 1. Plan Mode
- Scope, risks, acceptance criteria (AC)
- Tests and file plan
- Rollback strategy
- **No code generated**

#### 2. Ask Mode
- Open questions
- Recommended defaults

#### 3. Code Mode
- Tests-first approach
- Minimal patch (diff-only)

### Key Commands & Controls
- `/review` - AI risk map + missing tests
- `/auto-merge` - Green lane only
- `/rollback` - Ready revert patch
- `/approve` - Gate to write files

### Ground Rules
**Workflow:** patch preview → tests green → `/approve` → apply
**No big-bang prompts**

---

## Version Control for AI Codegen

- **Diff-only patches** • branch per ticket
- **Conventional commits** • signed PRs
- Store prompts in `/docs/claude/` (versioned)
- **Never auto-apply without preview & gate**

---

## Context Engineering is King

Best practices for providing context:
- Target specific files/paths
- Paste only relevant snippets
- Summarize long logs
- Pin constraints (performance/accessibility/security)
- Prune/clear between tasks
- Keep prompts compact

---

## AI-First Development Lifecycle

**Idea** → **PRD** → **Tech Spec** → **Arch** → **Tests** → **Code** → **CI** → **Review** → **Release**

### 1. Idea + UI/UX
- Well-defined problem statements
- Reference UIs

### 2. PRDs - The Holy Grail
- Writing/Generating PRDs
- Multiple PRD documents

### 3. Tech Spec
- Contracts
- Data model
- Deployment

### 4. Architecture
- Context → Containers → Components
- Shared types

### 5. Testing Strategy
- Success + error scenarios per ticket
- UI snapshots
- Touched-code coverage

### 6. TODOs & Parallel Lanes
- Definition and tracking

---

## Repository Best Practices

### Good Defaults
- **Monorepo vs Multi-repo** decision
- devcontainer
- lint/format
- pre-commit hooks
- scripts

### CI/CD Pipeline
Block on:
- Lint
- Typecheck
- Tests
- Preview

---

## PR Workflow + Merge Matrix

### Branching Strategy
- Conventional commits
- AI review → human approve

### Merge Categories

**🟢 Green Lane (Auto-merge)**
- Docs/format/typed codegen

**🟡 Yellow Lane (AI review + 1 human)**
- Small features
- Migrations

**🔴 Red Lane (2 humans + staging)**
- Security
- Infrastructure
- Dependencies
- SEO logic

---

## Prompt Patterns

Store in **claude.md files**

---

## Hands-On Project

### Build Your Dream Project for Strike Money

**Tech Stack:**
- Next.js
- Node.js
- Cloudflare
- Supabase/Postgres
- SSR pages
- DB-backed publish
- Dynamic sitemap

**Let's get our hands dirty!**