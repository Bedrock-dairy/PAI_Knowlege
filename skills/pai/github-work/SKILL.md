---
name: github-work
description: "Edit files in a repo by text message, commit and push."
version: 0.1.0
metadata:
  hermes:
    tags: [PAI, GitHub, Git, Files]
    related_skills: [github]
---

# GitHub work

Repositories live in the projects folder (its path is in `AGENTS.md`). The person and other agents may use the same copies, so check the state first.

## Steps
1. `cd` into the repository. If it is not there, `git clone` it into the projects folder.
2. Run `git status --short --branch`.
   - Changes you did not make: leave them alone. Work in a separate copy with `git worktree add ../<repo>-<task> -b <task>`.
   - Clean: `git fetch`, switch to the default branch, `git pull --ff-only`.
3. Pick where to commit:
   - Text, notes or data files, or the person said "push it": the default branch.
   - Code, or anything another person relies on: a new branch.
4. Read the file, make the smallest change that does the job, read it back. If the repository has tests, run them.
5. Look at `git diff`. Check that it has no tokens, private notes or unrelated files.
6. `git add <the files>`, `git commit -m "<what changed>"`, `git push -u origin HEAD`.
7. Check it arrived: `git fetch` and `git status -sb` must not say `ahead`.
8. Reply with what changed and a link: `https://github.com/<owner>/<repo>/commit/<id>`. For a branch, offer to open a pull request.

For issues, reviews and pull requests, load the `github` skill.

## If the push fails
- `403` or `Permission denied`: the signed-in GitHub account (`gh auth status`) has no write access to this repository. Say which repository. The work is safe in the local commit.
- `rejected`: someone pushed first. `git pull --rebase`, check the result, push again. If there is a conflict you cannot settle, stop and show it.
- Force pushing is blocked on purpose. Do not look for a way around it.

## PAI itself
You can improve this agent by changing the PAI repository. After the push, ask for a yes and run `./pai update --yes` in that folder. The change works from the next chat (`/new`). That repository is public: nothing private goes in it.
