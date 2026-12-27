# CLAUDE.md

Guidance for Claude Code and other coding agents working in this repository.

## Project rules

- Everything in this repository is in English: names, READMEs, code, comments, commit messages and docs.
- The project is for a general, international audience. Do not tailor scope or wording to a single country.
- Scope is limited to modeling and simulation, test and evaluation, education, standards-based calculation and analysis of open Earth observation data. Add nothing that jams, spoofs, attacks or transmits. See the Scope section of the README.
- This repository is public. Third-party reference PDFs and private research notes are not committed here; `.gitignore` excludes them on purpose. They live in the owner's private companion repository `metinemredonmez/em-system`. Never force-add them here.

## GitHub working rules

- GitHub is the source of truth for this project. A local folder is only a temporary copy.
- On a fresh clone, set up as the README describes. Name any missing `.env` files or certificates; never print their values in the chat.
- Start work with `git fetch`, then create a separate branch from the current `main`.
- When the work is done: run tests and build, commit, push and open a pull request. If everything passes, merge into `main`. If something fails, do not merge; tell the owner.
- Push unfinished work to its own branch as well. Leave no unpushed work at the end of a session.
- Push new documents as well. Because this repository is public, third-party PDFs and private notes go to the private companion repository `metinemredonmez/em-system`, not here. Never commit secrets.
- No force push. Only the owner deletes the local folder.
- When the owner asks for a "delete check" (in any language): look for anything that is not on GitHub, in this repository or in the private companion, then answer "SAFE TO DELETE" or "DO NOT DELETE: <reason>" in the owner's language.
