# HANDOFF.md — Session Handoff

## Right now

- **Date:** 2026-12-27
- **Current task:** The redesign is published. New versions of both courses (listening, spaced review, offline use, corrected furigana) are published too.
- **Exact next step:** Confirm the April 2027 visa changes with the Immigration Services Agency. Add the next field when the user has built it (see README.md).

## Task table

| Task | Status | Notes |
| ---- | ------ | ----- |
| Build home page | Done | verify.py passes |
| Download warehouse code to `倉庫/1号` | Done | Cloned from GitHub |
| "All fields" link in both courses | Done | Live in both courses |
| Publish | Done | https://sampurna321.github.io/ from main at root. Pushing to main updates the site |

## Decisions made (and why)

- Use the repository name `sampurna321.github.io` because it gives the short root address and shares saved progress with the courses. If the name changes, update the link in both courses.
- "Machi" (町, town) is a working name that matches Yado and Sōko. The user has not confirmed it.
- `accommodation.svg` is a copy of `inn.svg` from Yado. `build_art.py` draws `warehouse.svg` with the forklift in `forklift.txt`. Sōko has a copy as `art.svg`.

## Open questions

- Which fields come next?
- April 2027 visa changes were checked in secondary sources only. Confirm with the Immigration Services Agency, then review the visa steps in April 2027.

## Design update • 2026-12-27

Dark mode (shared choice `machi-theme`), shorter intro on phones and quieter exam buttons. Published on 2026-12-27 together with both courses.
