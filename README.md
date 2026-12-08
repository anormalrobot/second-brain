# second-brain

A second brain for coding agents, after Andrej Karpathy's
[LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f): a small Markdown vault in git that
Claude Code and Codex load through their own instruction files. The user steers and approves; the agent writes.
There are no hooks, no background writers and no automatic capture.

```
~/second-brain-vault/        git repository; Obsidian can open it
  AGENTS.md                  the schema: how agents read and write this vault (CLAUDE.md imports it)
  profile.md                 your general preferences, true in every project (≤ 60 lines)
  projects/<slug>.md         one note per project: Preferences, Now, Decisions, Open questions (≤ 150 lines)
  index.md, log.md           catalog of pages; append-only history
  wiki/topics/, wiki/sources/   cross-project knowledge; one summary per source
  raw/                       immutable sources you chose to keep
  archive/                   retired material, never loaded
```

What gets loaded, and how:

| | Claude Code | Codex |
|---|---|---|
| Profile, every session | `~/.claude/CLAUDE.md` imports `@~/second-brain-vault/profile.md` | `~/.codex/AGENTS.md` holds a copy |
| Project note, in that project | untracked `CLAUDE.local.md` imports the note | untracked `AGENTS.override.md` holds a copy |

Codex cannot import files, so its versions are copies that `brain sync` rewrites and `brain lint` checks. Both
clients reload these files after compaction. Everything else (index, wiki, sources) the agent reads when it needs to.

## Install

Python 3.9 or newer and git; nothing else.

```sh
git clone https://github.com/anormalrobot/second-brain.git ~/src/second-brain
mkdir -p ~/.local/bin ~/.claude/skills ~/.agents/skills
ln -s ~/src/second-brain/brain.py ~/.local/bin/brain     # ~/.local/bin must be on your PATH
brain init                          # creates ~/second-brain-vault (or adds missing files to an existing one)
brain sync                          # adds the profile block to ~/.claude/CLAUDE.md and ~/.codex/AGENTS.md
brain connect ~/code/my-project     # creates projects/my-project.md, CLAUDE.local.md, AGENTS.override.md
```

If Codex is not installed yet (no `~/.codex`, or `$CODEX_HOME`), `brain sync` skips the Codex profile block; rerun
`brain sync` after installing Codex.

Then link the skill for both clients: `ln -s ~/src/second-brain/skills/brain ~/.claude/skills/brain` and
`ln -s ~/src/second-brain/skills/brain ~/.agents/skills/brain` (older Codex versions read `~/.codex/skills`).

- Use another vault with `brain --vault PATH <command>` or `BRAIN_VAULT=PATH`; the skill always passes `--vault`.
- Claude Code asks once to approve the import from outside the project. Agents write to the vault from other
  projects, so allow that folder: `additionalDirectories` in Claude Code's settings, `writable_roots` under
  `[sandbox_workspace_write]` in Codex's `config.toml`.
- A project note owns one directory (its `dir:` field); `connect` refuses a directory another note owns.
- `connect` lists both files in `.git/info/exclude`, never overwrites a file it did not write (or one you edited)
  unless you pass `--force`, and is safe to rerun. In a project with its own `AGENTS.md` it does not write
  `AGENTS.override.md`, because that would hide the team file from Codex; it writes `CLAUDE.local.md`, prints a
  warning and exits 0 (the note then works in Claude Code only). Claude Code then reads that `AGENTS.md` only with its project
  instructions setting at `claude-md-and-agents-md`. If a project gains an `AGENTS.md` later, sync and lint report
  the old override until you delete the generated `AGENTS.override.md` (and remove the note's `dir:` too if you
  do not want the project connected).

## Use

Talk to the agent. When you state a preference or accept a decision, it records it in the project note with the
date and your words, then stages the named files and shows you `git diff --staged`; you approve, and it commits. The `brain` skill has the procedures:
checkpoint the project's Now, record a decision, ingest one source from `raw/`, answer from the vault and file the
answer back, lint.

- `brain sync` after the vault changes (profile, notes, pages): rewrites `index.md`'s catalog and the Codex copies.
- `brain lint` checks frontmatter, links, orphans, size budgets, the log, stale or hand-edited generated files and
  changes to `raw/`. No model calls; exit code 1 on errors.

## Earlier versions

Up to [v0.6.6](https://github.com/anormalrobot/second-brain/tree/v0.6.6) this was a Claude Code and Codex
plugin with hooks that recorded every turn, compiled records into notes and injected briefs. 1.0 drops all of it:
the clients now load and reload instruction files on their own, and unreviewed automatic notes were the main source
of errors. The research behind this change is summarized in the 1.0 pull request.

## License

MIT
