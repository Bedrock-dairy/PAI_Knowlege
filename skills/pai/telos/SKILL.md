---
name: telos
description: "TELOS intake and updates: who the person is, goals, energy."
version: 0.1.0
metadata:
  hermes:
    tags: [PAI, TELOS, Goals, Onboarding]
    related_skills: [second-brain, growth]
---

# TELOS

TELOS is the written picture of this person: 12 pages in `TELOS/`, filled from 16 questions.
`VAULT` below means the vault command given in `AGENTS.md`.

## When to use
- The person says "start", "intake", "TELOS" or "get to know me", or `AGENTS.md` says the intake is not finished.
- Something about them changed: a goal hit or dropped, a new project, a new way they want to be spoken to.

## Intake: one question at a time
1. Run `VAULT intake next`. It prints the next unanswered question. Progress is saved on disk, so continue from there even after a restart.
2. Send the question and its tip. Send one question only, then wait. Voice notes are fine.
3. If the answer is too vague to act on, ask one follow-up. Do not ask a second.
4. Save the person's own words with `write_file` to `Inbox/answer.md`, then run `VAULT intake save <number> Inbox/answer.md`.
5. Repeat from step 1. "Skip" → `VAULT intake skip <number>`. "Later" → stop. The place is kept.

When it prints `CORE DONE`, write the pages from the answers so far, so the person can start. Then ask one more question a day, at the end of a chat. When it prints `INTAKE COMPLETE`, update the pages with the rest.

Do not praise answers or comment on each one. If two answers pull against each other, such as a goal and a weakness, say so and ask which wins.

## Write the pages
1. Run `VAULT intake show` to get every answer.
2. Read `references/pages.md` in this skill for the sections of each page.
3. Write one page at a time. Turn answers into clear prose. Do not paste questions and answers.
4. Mark anything you inferred with `(inferred)`. Leave a section as `Not known yet` instead of making something up.
5. Fill in **Snapshot** in the vault's `AGENTS.md`, under 1,200 characters: role, top 3 goals with numbers and deadlines, 2 strengths to use, 2 weaknesses to watch, decision style, voice, off-limits topics. It is loaded in every chat.
6. Set the briefings to match question 12, once it is answered. Use the `briefings` skill.
7. Run `VAULT save "TELOS written from intake"`. Fix what it reports.
8. Send the person: their top 3 goals in one line each, the strength that helps most, the weakness most likely to get in the way, and the first action to take today. Ask what you got wrong.

## Updates later
Change only the page that is affected, add a dated line to its review log if it has one, update the Snapshot if it is now wrong, then `VAULT save "<what changed>"`. Old versions stay in the vault's history.

## Pitfalls
- TELOS is private. It never goes in the knowledge base or a repository.
- One good day is not a new identity. Change Mission or Identity only when the person says so.
