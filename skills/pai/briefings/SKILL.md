---
name: briefings
description: "Morning brief, weekly review, and when to reach out."
version: 0.1.0
metadata:
  hermes:
    tags: [PAI, Briefing, Review, Schedule]
    related_skills: [growth, telos]
---

# Briefings

## Choose the cadence
Two jobs come installed but paused: `morning-brief` (weekdays 07:00) and `weekly-review` (Fridays 16:00). Match them to question 12 with the `cronjob_manage` tool:

| Answer | Do |
|---|---|
| Every morning | resume `morning-brief` and `weekly-review` |
| End of week only | resume `weekly-review` |
| Only when it matters | resume `morning-brief`, and rely on the silent rule below |
| Never | leave both paused |

Change the time when the person asks. Confirm by listing the jobs.

## Morning brief
Read `TELOS/04-Goals.md`, `TELOS/07-Projects.md`, `TELOS/09-Communication.md`, and in the knowledge base `Business/pipeline.md` and `Business/goals.md`. Then write, in under 120 words:
1. **Today's one thing**: the action that moves a goal most, and which goal.
2. **Due**: pipeline steps and deadlines for today, and any that are late.
3. **Worth knowing**: at most 2 items on topics from `TELOS/10-Interests.md`, with links. Leave this out if you did not find anything new.

If the person chose "only when it matters" and nothing is due, late or important, answer with exactly `[SILENT]`.

## Weekly review
Under 200 words:
1. **Done**: from `Wiki/log.md` in both vaults, and what changed in the pipeline.
2. **Goals**: each goal, on track or behind, and the number that shows it. Write `no number yet` if there is none.
3. **Stuck**: anything without movement for 2 weeks.
4. **Next week**: 3 actions at most, tied to goals.
5. One question that would help you help them better.

A scheduled job cannot ask for approval, so read and report only. Do not change files.
