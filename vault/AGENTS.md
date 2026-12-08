# Second brain

This folder is the user's second brain, after Karpathy's LLM Wiki idea: plain Markdown that you, the agent,
maintain for the user. You were given access to it next to the project you are working on. Read it for context and
keep it useful. You may edit it freely.

## Layout

- `profile.md`: the user's general preferences, true in every project.
- `projects/<name>.md`: one note per project: its preferences, current state and decisions. Copy
  `projects/_template.md` to start one.
- `wiki/`: reusable knowledge and summaries of sources.
- `raw/`: original sources. Don't edit them.
- `index.md`: catalog of the pages.
- `log.md`: short dated history.

## Principles

- Keep notes short and current. Write what you can't get from the code or git history.
- Record what the user decides or corrects, in their words when useful.
- Prefer updating a note over appending to it; remove what is outdated.
- Keep `index.md` and `log.md` roughly in step with what you change.
- Never store secrets.
- Committing to git is a convenience: do it when you like, with a short message.
- Use your judgment.
