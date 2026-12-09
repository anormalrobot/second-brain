# second-brain

A second brain for coding agents, after Andrej Karpathy's
[LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f): a plain Markdown folder you hand to
Claude Code or Codex next to your project. The agent reads it and keeps it up to date. No scripts, no hooks.

## Setup

Copy `vault/` somewhere, and optionally make it a git repository:

```sh
git clone https://github.com/anormalrobot/second-brain.git
cp -r second-brain/vault ~/second-brain-vault
cd ~/second-brain-vault && git init
```

Optionally link the `brain` skill for both clients (run from the directory you cloned into):

```sh
mkdir -p ~/.claude/skills ~/.agents/skills && ln -s "$PWD/second-brain/skill/brain" ~/.claude/skills/brain && ln -s "$PWD/second-brain/skill/brain" ~/.agents/skills/brain
```

## Use

**Claude Code**: `claude --add-dir ~/second-brain-vault`, or `/add-dir ~/second-brain-vault` in a session. To keep a
project's preferences after compaction, link its note as `CLAUDE.local.md` in the project root (Claude Code reloads
that file after compaction):

```sh
ln -s ~/second-brain-vault/projects/<name>.md CLAUDE.local.md
echo CLAUDE.local.md >> "$(git rev-parse --git-path info/exclude)"   # in a git repo, so it isn't committed
```

**Codex**: `codex --add-dir ~/second-brain-vault`, and tell it to read the vault's `AGENTS.md`.

With the skill linked, type `/brain` (Codex: `$brain`) or just start working; in Claude Code it also creates the link.

That's it.

## Earlier versions

Up to [v0.6.6](https://github.com/anormalrobot/second-brain/tree/v0.6.6) this was a Claude Code and Codex
plugin with hooks that recorded every turn, compiled records into notes and injected briefs. 1.0 drops all of it:
basic is better, and unreviewed automatic notes were the main source of errors.

## License

MIT
