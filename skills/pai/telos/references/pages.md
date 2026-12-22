# TELOS pages

Sections for each page. Add a theme of your own when the answers call for it.

## The 12 pages and their index

| # | File | Sections to Synthesize |
|---|------|----------------------|
| 00 | `00-TELOS-Index.md` | Master dashboard — links all dimensions, shows status, quick reference |
| 01 | `01-Identity.md` | Core essence, operating profile (decision style, communication preference), personal signals, boundaries |
| 02 | `02-Mission.md` | Core mission statement, why it matters, milestones, connection to current work |
| 03 | `03-Energy.md` | Sacred flow states (with protection strategy), energy drains (with mitigation), daily pattern, current conflicts |
| 04 | `04-Goals.md` | 5-year vision anchor, 3 concrete 12-month goals (what/why/deadline/metric/status/actions), review log |
| 05 | `05-Challenges.md` | Strategic challenges (3), daily friction table, energy drains, what PAI should solve |
| 06 | `06-Strategies.md` | Delegation playbook (top 5 tasks), delegation principles, energy protection strategy, admin batching, recovery rituals |
| 07 | `07-Projects.md` | Active projects (3 max) — what/why/status/actions, interdependencies diagram |
| 08 | `08-History.md` | Where I've been, what shaped me, key transitions table, patterns from the past |
| 09 | `09-Communication.md` | How to talk to me (creative→reality loop), tone guide, how I talk to others, channel preferences |
| 10 | `10-Interests.md` | Tier 1 (daily), Tier 2 (weekly), Tier 3 (monthly) — what to surface and why, feed inventory table |
| 11 | `11-Tools.md` | Core tools table (tool/use case/integration/status), how PAI integrates per tool, tool wishlist |
| 12 | `12-Strengths-Weaknesses.md` | Strengths with proof (real wins), weaknesses with the pattern and what it cost, how to use each strength on a goal, how PAI should call out each weakness |

## YAML Frontmatter (every page)

```yaml
---
title: [Dimension Name] — [User Name or Description]
created: YYYY-MM-DD
updated: YYYY-MM-DD
type: telos-dimension
tags: [telos, dimension-name, relevant-tags]
---
```

## Wikilink Rules

- Every page must link to at least 2 other TELOS pages
- Common links: `[[00-TELOS-Index|TELOS Index]]`, `[[01-Identity|Identity]]`, `[[02-Mission|Mission]]`, `[[04-Goals|Goals]]`, `[[07-Projects|Projects]]`
- Link a project or company only when it has a page in `Wiki/`
- Use `[[Page Name|Display Text]]` format for clean display


## Status in the index

Mark each page in `00-TELOS-Index.md`: 🟢 Populated, 🟡 Partial or 🔴 Sparse.

## Process, do not paste

**Bad (Q&A paste):**
```markdown
## Q1 — Identity & Current State
**Q:** In one paragraph: who are you...
**A:** So I'm a developer from day to day...
```

**Good (synthesized):**
```markdown
## Core Essence
Software developer with a focus on AI infrastructure. Days split between coding and architecture...

## Operating Profile
### Decision Style
Gut-first, then think/strategize, then soundboard with trusted people...
```

**Technique:** Read all answers for a dimension, identify themes, group by theme, write coherent prose. The questions are scaffolding — invisible in the final page.
