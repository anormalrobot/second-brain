# second-brain

A second brain for coding agents, after Andrej Karpathy's
[LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f): a plain Markdown folder in git that
you hand to Claude Code or Codex next to your project. The user steers and approves; the agent writes. There are no
scripts, hooks, background writers or automatic capture.

```
~/second-brain-vault/        git repository; Obsidian can open it
  AGENTS.md                  the schema: how agents read and write this vault
  CLAUDE.md                  one line, @AGENTS.md, so Claude Code gets the same instructions
  profile.md                 your general preferences, true in every project
  projects/<slug>.md         one note per project: Preferences, Now, Decisions, Open questions
  index.md, log.md           catalog of pages; append-only history
  wiki/topics/, wiki/sources/   cross-project knowledge; one summary per source
  raw/                       immutable sources you chose to keep
```

## Setup

Once:

```sh
git clone https://github.com/anormalrobot/second-brain.git
cp -r second-brain/vault ~/second-brain-vault && cd ~/second-brain-vault && git init && git add -A && git commit -m "vault created"
```

## Use

Start your agent in the project and give it the vault as an extra directory.

**Claude Code**: `claude --add-dir ~/second-brain-vault`, or `/add-dir ~/second-brain-vault` inside a session.
This lets Claude read the vault and edit it under your usual permission mode. By default Claude Code does not load
`CLAUDE.md` from an added directory. To have it load the vault's `CLAUDE.md` (and with it `AGENTS.md`) at startup,
set `CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD=1`, for one launch or in the `env` block of
`~/.claude/settings.json`:

```sh
CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD=1 claude --add-dir ~/second-brain-vault
```

Listing the vault under `permissions.additionalDirectories` in settings makes the access permanent, but a directory
added that way grants file access only: its `CLAUDE.md` is not loaded even with the variable set.

**Codex**: `codex --add-dir ~/second-brain-vault` makes the vault writable next to the project. Codex reads
`AGENTS.md` only from the project (root down to the current directory) and from `~/.codex`, not from added
directories, so start by telling it to read the vault.

Without the variable, or in Codex, open with one line:

> Read ~/second-brain-vault/AGENTS.md and projects/my-project.md, then ...

## Daily habits

- When you state a preference, correct the agent or accept a decision, tell it to record it. It writes a dated
  bullet with your words into the project note (or `profile.md` if it holds everywhere).
- At the end of a piece of work, ask it to update the project's `## Now`.
- Give it sources one at a time to ingest into `raw/` and `wiki/sources/`.
- Review every change: the agent stages the files it changed, shows `git diff --staged` and commits only when you
  say so. Ask it now and then to run the self-check in `AGENTS.md`.

## Earlier versions

Up to [v0.6.6](https://github.com/anormalrobot/second-brain/tree/v0.6.6) this was a Claude Code and Codex
plugin with hooks that recorded every turn, compiled records into notes and injected briefs. 1.0 drops all of it:
basic is better, and unreviewed automatic notes were the main source of errors.

## License

MIT
