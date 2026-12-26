# AGENTS.md — Project Instructions

> This is the ONE file every AI reads. Claude Code reads it via CLAUDE.md,
> Codex / Cursor / OpenCode read it directly, Gemini CLI via GEMINI.md.

## Project

- **Name:** Machi (folder ホーム)
- **What it does:** Home page where students choose a 特定技能1号 field and open its practice site.
- **Who it is for:** Foreign learners of Japanese who want to come to Japan, or who live in Japan and want to change to 特定技能.

## Stack

- Plain HTML, CSS and JavaScript. No build step.
- **Run it:** `python -m http.server 8321`
- **Test it:** `python verify.py` while the server runs

## Rules

- Read `memory-bank/activeContext.md`, `memory-bank/progress.md` and `HANDOFF.md` before starting any work.
- Do not redo a task marked Done in `progress.md`.
- Each course stays a separate project and repository. Never merge them into this one.
- Only read the courses' saved progress. Never write to their localStorage keys.
- Keep English short and simple. Put furigana on every kanji word in the content.
- Check visa and exam facts against official sources before changing them.
- Ask before publishing.
- Explain in simple words what changed and how to check it.

## Do not touch

- Private files outside this project folder
- The textbook PDFs in `Books and Guides`

## Before you finish a session

Update `HANDOFF.md`, `memory-bank/activeContext.md` and `memory-bank/progress.md`, then commit to git once the repository exists.
