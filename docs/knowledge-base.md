> This is the idea behind the second brain. How PAI does it in practice is in `skills/pai/second-brain/SKILL.md`, and the checks are in `tools/vault.py`.

# Obsidian
The obsidian vault will play a massive role inside our operation as it will be the central hub of Knowledge. The evergrowing and interlinked knowledge base of our PAI agent.

## Important to note
It will be seeded through 3 ways:
1) Telos intake- The 14 questions questionnaire that will seed the TELOS vault.
2) Sources- Research and articles that the user requests. This is youtube links, article research
3) Memory- Conversation that occur with Hermes and stores memory.

# How it will be processed
## LLmWiki concept
### The core idea
Most people's experience with LLMs and documents looks like RAG: you upload a collection of files, the LLM retrieves relevant chunks at query time, and generates an answer. This works, but the LLM is rediscovering knowledge from scratch on every question. There's no accumulation. Ask a subtle question that requires synthesizing five documents, and the LLM has to find and piece together the relevant fragments every time. Nothing is built up. NotebookLM, ChatGPT file uploads, and most RAG systems work this way.

The idea here is different. Instead of just retrieving from raw documents at query time, the LLM incrementally builds and maintains a persistent wiki — a structured, interlinked collection of markdown files that sits between you and the raw sources. When you add a new source, the LLM doesn't just index it for later retrieval. It reads it, extracts the key information, and integrates it into the existing wiki — updating entity pages, revising topic summaries, noting where new data contradicts old claims, strengthening or challenging the evolving synthesis. The knowledge is compiled once and then kept current, not re-derived on every query.

This is the key difference: the wiki is a persistent, compounding artifact. The cross-references are already there. The contradictions have already been flagged. The synthesis already reflects everything you've read. The wiki keeps getting richer with every source you add and every question you ask.

You never (or rarely) write the wiki yourself — the LLM writes and maintains all of it. You're in charge of sourcing, exploration, and asking the right questions. The LLM does all the grunt work — the summarizing, cross-referencing, filing, and bookkeeping that makes a knowledge base actually useful over time. In practice, I have the LLM agent open on one side and Obsidian open on the other. The LLM makes edits based on our conversation, and I browse the results in real time — following links, checking the graph view, reading the updated pages. Obsidian is the IDE; the LLM is the programmer; the wiki is the codebase.

This can apply to a lot of different contexts. A few examples:

Personal: tracking your own goals, health, psychology, self-improvement — filing journal entries, articles, podcast notes, and building up a structured picture of yourself over time.
Research: going deep on a topic over weeks or months — reading papers, articles, reports, and incrementally building a comprehensive wiki with an evolving thesis.
Reading a book: filing each chapter as you go, building out pages for characters, themes, plot threads, and how they connect. By the end you have a rich companion wiki. Think of fan wikis like Tolkien Gateway — thousands of interlinked pages covering characters, places, events, languages, built by a community of volunteers over years. You could build something like that personally as you read, with the LLM doing all the cross-referencing and maintenance.
Business/team: an internal wiki maintained by LLMs, fed by Slack threads, meeting transcripts, project documents, customer calls. Possibly with humans in the loop reviewing updates. The wiki stays current because the LLM does the maintenance that no one on the team wants to do.
Competitive analysis, due diligence, trip planning, course notes, hobby deep-dives — anything where you're accumulating knowledge over time and want it organized rather than scattered.

### Architecture
There are three layers:

Raw sources — This is part of sources seeded by the user initially through Telos, added Sources and Memory. Articles, papers, images, data files. These are immutable — the LLM reads from them but never modifies them. This is your source of truth. 

The wiki — a directory of LLM-generated markdown files. Summaries, entity pages, concept pages, comparisons, an overview, a synthesis. The LLM owns this layer entirely. It creates pages, updates them when new sources arrive, maintains cross-references, and keeps everything consistent. You read it; the LLM writes it.

The schema — This is the key configuration file- The main themes are setup during TELOS Take in and conversation. Dictated by seeded data. a document (e.g. CLAUDE.md for Claude Code or AGENTS.md for Codex) that tells the LLM how the wiki is structured, what the conventions are, and what workflows to follow when ingesting sources, answering questions, or maintaining the wiki. It's  makes the LLM a disciplined wiki maintainer rather than a generic chatbot. You and the LLM co-evolve this over time as you figure out what works for your domain.

### Indexing and logging

index.md is content-oriented. It's a catalog of everything in the wiki — each page listed with a link, a one-line summary, and optionally metadata like date or source count. Organized by category (entities, concepts, sources, etc.). The LLM updates it on every ingest. When answering a query, the LLM reads the index first to find relevant pages, then drills into them. This works surprisingly well at moderate scale (~100 sources, ~hundreds of pages) and avoids the need for embedding-based RAG infrastructure.

log.md is chronological. It's an append-only record of what happened and when — ingests, queries, lint passes. A useful tip: if each entry starts with a consistent prefix (e.g. ## [2026-04-02] ingest | Article Title), the log becomes parseable with simple unix tools — grep "^## \[" log.md | tail -5 gives you the last 5 entries. The log gives you a timeline of the wiki's evolution and helps the LLM understand what's been done recently.
## Wiki essential info
You now understand the concept about the wiki. It is comprehensive and well detailed. Now the Important thing is to logically structure it. Arguably one of the harder solutions to build. Because each person will have their own interest and goals. Making a fingerprint wiki. The information collected from TELOS intake will establish a good layout of what are the main themes and wiki of the persons life (for example they enjoy football, AI news, Political news, Working at a bank, Has personal interest of fishing and want to improve their weight and overall health). This example shows clear theems the person cares about and should form the pillars of Wiki. While the expansion occursn during normal conversation, interaction and source compiling it could clearly occur that new pillars will form, and will need to be accomodated for.

# Linting and refinement.
The lint process is very important and will need to be done once, when 5 additional sources are added. To ensure that everything is processed. And the wikilinks work, and not dysfunctional. To keep the structure organised and well kept. Otherwise it would get out of hand and ugly/chaos.