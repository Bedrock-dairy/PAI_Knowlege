#!/usr/bin/env python3
"""Vault bookkeeping for PAI: intake progress, sources, link checks and history.

Run it from inside a vault, or pass --vault. It needs only Python 3.9+ and, for history, git.
"""
import argparse
import datetime
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

QUESTIONS = Path(__file__).resolve().with_name("questions.md")
TIDY_EVERY = 5
TYPES = ("source", "entity", "concept", "comparison", "synthesis")
CORE = 7  # after this many questions the agent is ready to use
LINK = re.compile(r"\[\[([^\]|#]+)")
CODE = re.compile(r"```.*?```|`[^`\n]*`", re.S)


def today():
    return datetime.date.today().isoformat()


def find_vault(arg):
    start = Path(arg).expanduser().resolve() if arg else Path.cwd().resolve()
    for folder in [start] if arg else [start, *start.parents]:
        if (folder / "Wiki" / "index.md").is_file():
            return folder
    sys.exit(f"No vault at {start} (no Wiki/index.md).")


def input_text(vault, name):
    path = Path(name).expanduser()
    path = path if path.is_absolute() else vault / path
    if not path.is_file():
        sys.exit(f"File not found: {path}")
    text = path.read_text(encoding="utf-8").strip()
    if not text:
        sys.exit(f"File is empty: {path}")
    return path, text


def finish_input(vault, path):
    """Drafts in Inbox are used up once filed. Files from anywhere else are left alone."""
    if (vault / "Inbox") in path.resolve().parents:
        path.unlink()


def log(vault, message):
    with (vault / "Wiki" / "log.md").open("a", encoding="utf-8") as f:
        f.write(f"## [{today()}] {' '.join(message.split())}\n")


# --- intake ---------------------------------------------------------------

def questions():
    text = QUESTIONS.read_text(encoding="utf-8")
    found = {}
    for part in re.split(r"^### Q", text, flags=re.M)[1:]:
        number, title = re.match(r"(\d+)\. (.+)", part).groups()
        question = re.search(r"\*\*Question:\*\* (.+?)\n\n\*\*Tip:", part, re.S).group(1)
        tip = re.search(r"\*\*Tip:\*\* (.+)", part).group(1)
        files = re.findall(r"`([^`]+)`", re.search(r"\*\*Files:\*\* (.+)", part).group(1))
        found[int(number)] = {"title": title, "question": question, "tip": tip, "files": files}
    return found


def intake_path(vault):
    return vault / "Sources" / "telos-intake.json"


def load_answers(vault):
    path = intake_path(vault)
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}


def print_next(vault):
    if not (vault / "TELOS").is_dir():
        sys.exit("This vault has no TELOS. Use the person's private vault.")
    asked, answers = questions(), load_answers(vault)
    left = [n for n in asked if str(n) not in answers]
    if not left:
        print("INTAKE COMPLETE")
        return
    if left[0] == CORE + 1:
        print("CORE DONE: write the pages now. The other questions can follow one a day.\n")
    q = asked[left[0]]
    print(f"QUESTION {left[0]} of {len(asked)} ({q['title']})\n\n{q['question']}\n\nTip: {q['tip']}")


def intake(vault, args):
    if args.action == "next":
        print_next(vault)
        return
    asked, answers = questions(), load_answers(vault)
    if args.action == "show":
        for n, q in asked.items():
            answer = answers.get(str(n), {}).get("answer") or "(no answer)"
            print(f"## Q{n} {q['title']} -> {', '.join(q['files'])}\n{answer}\n")
        return
    if args.number not in asked:
        sys.exit(f"Give a question number from 1 to {len(asked)}.")
    if args.action == "save" and not args.file:
        sys.exit("Give the file that holds the answer.")
    path = text = None
    if args.action == "save":
        path, text = input_text(vault, args.file)
    answers[str(args.number)] = {"answer": text, "date": today()}
    target = intake_path(vault)
    temp = target.with_suffix(".tmp")
    temp.write_text(json.dumps(answers, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    temp.replace(target)
    if path:
        finish_input(vault, path)
    print(f"Question {args.number}: {'saved' if path else 'skipped'}.\n")
    print_next(vault)


# --- sources --------------------------------------------------------------

def split_page(text):
    match = re.match(r"---\n(.*?)\n---\n?", text, re.S)
    return (match.group(1), text[match.end():]) if match else ("", text)


def sources(vault):
    return sorted((vault / "Sources").rglob("*.md"))


def field(head, name):
    match = re.search(rf"^{name}: (.*)$", head, re.M)
    return match.group(1) if match else ""


def add_source(vault, args):
    path, text = input_text(vault, args.file)
    digest = hashlib.sha256(text.encode()).hexdigest()
    for old in sources(vault):
        if field(split_page(old.read_text(encoding="utf-8"))[0], "sha256") == digest:
            finish_input(vault, path)
            print(f"Already saved: {old.relative_to(vault)}")
            return
    slug = re.sub(r"[^\w]+", "-", args.title.lower()).strip("-_")[:60] or "source"
    target, n = vault / "Sources" / f"{today()}-{slug}.md", 2
    while target.exists():
        target, n = vault / "Sources" / f"{today()}-{slug}-{n}.md", n + 1
    head = (f"---\ntitle: {json.dumps(args.title, ensure_ascii=False)}\nurl: {json.dumps(args.url)}\n"
            f"saved: {today()}\nsha256: {digest}\n---\n\n")
    target.write_text(head + text + "\n", encoding="utf-8")
    finish_input(vault, path)
    log(vault, f"ingest | {args.title}")
    print(f"Saved: {target.relative_to(vault)}\nNow write its summary page: Wiki/source-{target.stem[11:]}.md")


def untidied(vault):
    entries = re.findall(r"^## \[[\d-]+\] (ingest|lint)\b", (vault / "Wiki" / "log.md").read_text(encoding="utf-8"), re.M)
    return next((i for i, kind in enumerate(reversed(entries)) if kind == "lint"), len(entries))


# --- checks and history ---------------------------------------------------

def lint(vault):
    pages = [p for p in vault.rglob("*.md")
             if not {".git", ".obsidian", "Inbox", "Sources", "Bot updates"} & set(p.relative_to(vault).parts[:-1])
             and p.name != "AGENTS.md"]
    targets = set()
    for p in pages + sources(vault):
        rel = p.relative_to(vault).with_suffix("").as_posix().lower()
        targets |= {rel, p.stem.lower()}
    problems, linked = [], set()
    index = vault / "Wiki" / "index.md"
    in_index = set()
    for p in pages:
        name = p.relative_to(vault).as_posix()
        text = p.read_text(encoding="utf-8", errors="replace")
        found = set()
        for raw in LINK.findall(CODE.sub("", text)):
            link = raw.strip().rstrip("\\").strip().lower()
            link = link[:-3] if link.endswith(".md") else link
            if link and link not in targets:
                problems.append(f"broken link: {name} -> [[{raw.strip()}]]")
            found.add(link.rsplit("/", 1)[-1])
        if p == index:
            in_index = found
        else:
            linked |= found - {p.stem.lower()}
    names = [p.stem.lower() for p in pages]
    for name in sorted({n for n in names if names.count(n) > 1}):
        problems.append(f"two pages share a name, so links to it are unclear: {name}")
    headers = ""
    for p in pages:
        if p.parent.name != "Wiki" or p.name in ("index.md", "log.md", "overview.md"):
            continue
        name = p.relative_to(vault).as_posix()
        if p.stem.lower() not in in_index:
            problems.append(f"not in Wiki/index.md: {name}")
        if p.stem.lower() not in linked:
            problems.append(f"no other page links here: {name}")
        head, body = split_page(p.read_text(encoding="utf-8", errors="replace"))
        headers += head + "\n"
        if field(head, "type") not in TYPES:
            problems.append(f"page header needs a type ({', '.join(TYPES)}): {name}")
        if len({raw.strip().lower() for raw in LINK.findall(CODE.sub("", body))} - {p.stem.lower()}) < 2:
            problems.append(f"links to fewer than 2 pages: {name}")
    for p in sources(vault):
        if p.name not in headers:
            problems.append(f"no page uses this source: {p.relative_to(vault).as_posix()}")
    return problems


def git(vault, *args):
    return subprocess.run(["git", "-C", str(vault), "-c", "user.name=PAI", "-c", "user.email=pai@localhost",
                           "-c", "core.hooksPath=/dev/null", "-c", "commit.gpgsign=false", *args],
                          capture_output=True, text=True)


def save(vault, args):
    log(vault, f"{args.kind} | {args.message}")
    if (vault / ".git").exists():
        git(vault, "add", "-A")
        done = git(vault, "commit", "-q", "-m", args.message)
        if done.returncode:
            sys.exit(f"Files are written, but history was not saved: {done.stderr.strip() or done.stdout.strip()}")
        print("Saved to the vault's history.")
    else:
        print("Files are written. This vault keeps no history of its own.")
    problems = lint(vault)
    if problems:
        print(f"To fix ({len(problems)}):\n- " + "\n- ".join(problems[:15]))
    if untidied(vault) >= TIDY_EVERY:
        print(f"TIDY-UP DUE: {untidied(vault)} sources since the last one.")


def main():
    parser = argparse.ArgumentParser(prog="vault", description=__doc__.split("\n")[0])
    parser.add_argument("--vault", help="vault folder (default: the one you are in)")
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("intake", help="the TELOS questions")
    p.add_argument("action", choices=["next", "save", "skip", "show"])
    p.add_argument("number", nargs="?", type=int)
    p.add_argument("file", nargs="?")
    p = sub.add_parser("source", help="file an original")
    p.add_argument("title")
    p.add_argument("file")
    p.add_argument("--url", default="")
    sub.add_parser("lint", help="check links and the index")
    p = sub.add_parser("save", help="log and keep a version")
    p.add_argument("message")
    p.add_argument("--kind", choices=["change", "query", "lint"], default="change",
                   help="query: an answer was filed; lint: a tidy-up was done")
    args = parser.parse_args()
    vault = find_vault(args.vault)
    if args.command == "intake":
        intake(vault, args)
    elif args.command == "source":
        add_source(vault, args)
    elif args.command == "save":
        save(vault, args)
    else:
        problems = lint(vault)
        print("\n".join(problems) or "No problems.")
        sys.exit(bool(problems))


if __name__ == "__main__":
    main()
