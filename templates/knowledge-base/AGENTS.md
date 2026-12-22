# Knowledge base

The team's shared vault, usually in Google Drive. Everyone's bot can read and change it, so it holds work knowledge only: nothing personal, no passwords or keys.

- `Business/`: goals, scorecard, pipeline, customers, decisions
- `Wiki/`: one page per topic, company or idea. Read `Wiki/index.md` first
- `Sources/`: originals. Never edit them
- `Inbox/`: drafts and unsorted notes

On the server, PAI's vault command is `python3 {repo}/tools/vault.py --vault {knowledge}`:

- `source "<title>" Inbox/<file> --url <url>` files an original
- `lint` checks links and the index
- `save "<what changed>"` logs the change and checks links. Run it after every change
