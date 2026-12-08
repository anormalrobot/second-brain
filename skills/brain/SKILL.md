---
name: brain
description: Read and update the user's second brain, a Markdown vault (default ~/second-brain-vault). Use to checkpoint a project's current state, record a preference or decision the user stated, ingest one source the user provides, answer a question from the vault and file the answer back, or check the vault with lint.
---

# Second brain

The vault path is named in the project's `CLAUDE.local.md` or `AGENTS.override.md` (default `~/second-brain-vault`).
Below, VAULT is that path and NOTE is the project's note, `VAULT/projects/<slug>.md`. VAULT/AGENTS.md is the schema:
read it before your first write in a session. Always name the vault, in quotes (paths may contain spaces), when you run brain: `brain --vault "VAULT" sync`,
`brain --vault "VAULT" lint`.

Every write follows the same rules: the smallest edit that does the job, dated evidence in the user's words, one
`log.md` line, then `brain --vault "VAULT" sync` (after any change to NOTE, profile.md or the set of pages). Then
commit only what you meant to change: stage the named files (`git -C "VAULT" add <file>...`, never `add -A`),
show `git -C "VAULT" diff --staged`, ask the user, and only after they approve commit with
`git -C "VAULT" commit -m "<kind>: <title>"`.

## Checkpoint the project's Now

Use at the end of substantive work, or when the user asks to save progress.
1. Replace the `## Now` section of NOTE with a few lines: today's date, where things stand, the next step, and who
   has to act (the user or an agent). Do not keep the old text there; it is in git and log.md.
2. Set `updated:` in the frontmatter to today.
3. Append `## [YYYY-MM-DD] now | <project>: <one-line state>` to VAULT/log.md.
4. Sync, stage, show the staged diff, commit on approval.

## Record a preference or decision

Use when the user states a preference or correction, or accepts a decision. Do not record your own proposals as
decisions; put them under `## Open questions` and say so.
1. Choose the place: holds in every project → VAULT/profile.md; this project only → NOTE `## Preferences`; an
   accepted decision → NOTE `## Decisions`.
2. Write one bullet: the rule, then `(user, YYYY-MM-DD: "exact words")`. Keep the quote short but verbatim.
3. Remove or strike through (`~~old~~ superseded YYYY-MM-DD`) what it replaces. Two contradictory rules must never
   stand side by side.
4. Update `updated:`, append `## [YYYY-MM-DD] decision | <title>` (or `preference`) to log.md, sync (profile.md
   too: Codex reads a copy), stage, show the staged diff, commit on approval.

## Ingest one source

One source at a time, with the user involved.
1. The source goes into VAULT/raw/ unchanged (copy it there if the user gave you a path or text). Never edit it
   afterwards.
2. Read it. Tell the user the key takeaways and which pages you would create or change. Wait for their direction.
3. Write `VAULT/wiki/sources/<slug>.md` with frontmatter `summary:`, `updated:`, `source: raw/<file>`, then a short
   summary and the key points, each pointing to where it is in the source.
4. Update the topic pages and project notes it affects. Each new claim cites `[[wiki/sources/<slug>]]`. Note
   contradictions with existing pages instead of silently overwriting them.
5. Append `## [YYYY-MM-DD] ingest | <title>` to log.md, sync, stage, show the staged diff, commit on approval.

## Answer from the vault and file the answer back

1. Read VAULT/index.md, then the pages it points to. Search with `grep -ril "<term>" VAULT --include=*.md`
   (skip `archive/`). For a specific fact or number, open the source in `raw/`, not just its summary.
2. Answer with citations (page paths). Keep what the vault says apart from your inference, and say what the vault
   does not know.
3. If the answer is worth keeping, offer to file it: `VAULT/wiki/topics/<slug>.md` with frontmatter, the answer,
   and a `## Sources` list of the pages and raw files used. Link it from the project notes that need it.
4. Append `## [YYYY-MM-DD] query | <title>` to log.md, sync, stage, show the staged diff, commit on approval.

## Lint

1. Run `brain --vault "VAULT" lint`. Exit code 1 means errors: fix them (most are fixed by sync; size budgets by
   tightening the note, moving history to log.md and reusable knowledge to wiki/topics/). Report the warnings.
2. Then read for what the script cannot see: contradictions between pages, decisions that were superseded, claims
   without evidence or with your own conclusions presented as the user's, a `## Now` that no longer matches reality,
   topics mentioned often that deserve a page.
3. List the fixes you propose; apply only the ones the user approves. Append `## [YYYY-MM-DD] lint | <summary>`,
   sync, stage, show the staged diff, commit on approval.
