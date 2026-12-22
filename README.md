# PAI

A personal agent for growth and business. It knows your goals, keeps a second brain that grows, works on your computer's files and GitHub repositories, and you reach it by Telegram.

It runs on [Hermes](https://github.com/NousResearch/hermes-agent) with any model, including a local one. Why it exists and where it is going: [Masterfile.md](Masterfile.md).

## What you can text it

| You send | It does |
|---|---|
| "start" | Asks 16 questions one at a time, by text or voice note, about your goals, strengths, weaknesses and business. It is ready to use after the first 7 |
| "Save this for me" and a link | Files the source, updates your wiki, tells you the 3 points that matter for your goals |
| "Add Sipho to the pipeline, call back Thursday" | Updates the team's pipeline |
| "In the website repo, change the price to R450 and push it" | Edits the file, commits, pushes, sends the link |
| "What should I do this week to hit goal 1?" | Answers from your goals, scorecard and pipeline |

It can also send a morning brief on weekdays and a weekly review on Fridays. Both are off until you choose them in question 12.

## Install

You need [Hermes](https://github.com/NousResearch/hermes-agent) with a model set (`hermes model`), Python 3.9 or newer, git, and the [GitHub CLI](https://cli.github.com). These steps are for Linux.

1. Sign in to GitHub on the server: `gh auth login`, then `gh auth setup-git`.
2. In Telegram, make a new bot with `@BotFather` for PAI, and get your numeric ID from `@userinfobot`.
3. Install:

       git clone https://github.com/Bedrock-dairy/PAI_Knowlege.git
       cd PAI_Knowlege
       ./pai setup --knowledge-base /path/to/google-drive/folder

   Mount the Drive folder first. Setup stops if it looks unmounted. Leave out `--knowledge-base` to start with a folder on the server.
4. Run `hermes gateway restart`, or `hermes gateway install` if it is not running yet.
5. Text your PAI bot: `start`.

`./pai check` shows what is missing. `./pai update` installs the newest version and keeps your notes, chats and settings.

## Where your data lives

    ~/PAI-data/
      private/          only yours: TELOS, Wiki, Sources, with full history
      knowledge-base/   shared with the team's bot: Business, Wiki, Sources
      projects/         git repositories the agent works in

Open `private` and `knowledge-base` as vaults in Obsidian. None of this goes into this repository, which is public.

## What it may do

PAI can use the whole computer, as the user that runs Hermes. Only your Telegram ID can talk to it.

- Hermes asks you in Telegram before it runs a risky command, such as deleting a folder.
- Force pushes and deleting repositories are blocked. This stops mistakes. It is not a security wall.
- **Your private vault is only private from other bots that cannot reach it.** A team bot running as the same computer user can read it. Run the team's bot in a container or as a different user.

## Change it

| File | What it is |
|---|---|
| `SOUL.md` | Who PAI is and its ground rules |
| `skills/pai/` | How it does each kind of work |
| `tools/questions.md` | The 16 questions |
| `cron/jobs.json` | The scheduled messages |
| `config.yaml` | Safety settings. Used on first install only |
| `templates/` | What new vaults start with |

Commit, then run `./pai update` and send `/new` to the bot. Run the tests with `python3 tests/test_pai.py`.
