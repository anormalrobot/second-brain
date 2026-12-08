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

## Use

**Claude Code**: `claude --add-dir ~/second-brain-vault`, or `/add-dir ~/second-brain-vault` in a session. Set
`CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD=1` if you want the vault's `CLAUDE.md` loaded too.

**Codex**: `codex --add-dir ~/second-brain-vault`, and tell it to read the vault's `AGENTS.md`.

That's it.

## Earlier versions

Up to [v0.6.6](https://github.com/anormalrobot/second-brain/tree/v0.6.6) this was a Claude Code and Codex
plugin with hooks that recorded every turn, compiled records into notes and injected briefs. 1.0 drops all of it:
basic is better, and unreviewed automatic notes were the main source of errors.

## License

MIT
