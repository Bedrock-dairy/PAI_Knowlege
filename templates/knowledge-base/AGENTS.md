# Knowledge base

The team's shared vault, usually in Google Drive. The whole team can read it, so it holds work knowledge only: nothing personal, no passwords or keys.

- `Business/`: goals, scorecard, pipeline, customers, decisions
- `Wiki/`: one page per topic, company or idea. Read `Wiki/index.md` first
- `Sources/`: originals. Never edit them
- `Inbox/`: drafts and unsorted notes
- `Bot updates/`: where the team's bot leaves its notes. PAI files them into the other folders

Write notes as `.md` files. `.docx` and `.xlsx` files here may be exports of Google Docs and Sheets: read them, never edit them.

On the server, PAI's vault command is `python3 {repo}/tools/vault.py --vault {knowledge}`:

- `source "<title>" Inbox/<file> --url <url>` files an original
- `lint` checks links and the index
- `save "<what changed>"` logs the change and checks links. Run it after every change
