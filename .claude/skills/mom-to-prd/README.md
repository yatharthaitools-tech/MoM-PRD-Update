# mom-to-prd

Collects meeting minutes, extracts decisions, and proposes edits to the RashiLokal PRDs in Confluence (space AAA1). It never edits a PRD until you confirm.

## Connectors

| Connector | Needed for | Required? |
| --- | --- | --- |
| Atlassian (Confluence) | Read PRDs, apply approved edits (write access needed only at the apply step) | Yes |
| Slack | `#rashilokal-tech` (C0CNLKCQH6X) MoM posts and threads | Yes |
| Google Drive | "Notes by Gemini" and transcript docs, Meet Recordings folder | Recommended |
| Claude Docs | MoM docs at claude.ai links. The doc must be shared with the session, or paste its text | Recommended |
| Google Calendar | Match notes to meetings; find meetings with no MoM | Optional |
| Gmail, Jira comments, pasted text | Extra MoM sources | Optional |
| Figma | Check a MoM against the design before proposing | Optional |

A source that is not connected is skipped and listed in the report.

## Use

- "check MoMs": collect and show what is new, no PRD analysis beyond the list
- "update PRD from MoM" / "apply today's meeting notes": full flow, ends at the review table
- "only Slack", "since 10 Dec", or a pasted link narrows the input

Reply to the table with `apply all`, `apply 1,3,5`, `edit 2: <new text>`, or `skip`.

## Files

- `SKILL.md`: the instructions Claude follows
- `state.json`: last-run time and processed MoM ids, so a MoM is never applied twice
- `scripts/state.py`: `show`, `last-run`, `check IDS`, `mark ID`, `finish` (dry runs never call `mark` or `finish`)

## Notes

- State is a local file. In a cloud session the container is reclaimed, so commit `state.json` after a real apply, or the next run will re-propose the same MoMs.
- Read-only on the Launch Tracker; tracker changes are listed for you to make.
