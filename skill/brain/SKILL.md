---
name: brain
description: Use when starting work in a project, when the user states a decision, preference or correction, or says "remember", "brain" or "second brain". Reads and updates the user's second-brain vault.
---

# Brain

The user's second brain is a plain Markdown vault at `~/second-brain-vault` (edit this path if yours is elsewhere).

1. Read the vault's `AGENTS.md`.
2. Find the note for the current project in `projects/`, by project name or by the project directory. If unsure which
   note it is, ask.
3. Follow its Preferences, and read Now and Decisions for context.
4. When the user decides or corrects something, update that note. If it holds in every project, put it in
   `profile.md` instead.
5. If the project has no note, create one from `projects/_template.md`.

If you cannot read the vault, tell the user to start with `--add-dir ~/second-brain-vault` (in Claude Code also
`/add-dir ~/second-brain-vault`).
