# MoM-PRD-Update

A Claude skill (`mom-to-prd`) that keeps RashiLokal PRDs in sync with what the team decided in meetings.

**Problem:** MoM decisions get lost in Slack threads and PRD comments, never reach the PRD, and tech builds from stale specs. Shipped features drift from what was discussed.

**What it does:** collects MoMs (Slack, Claude Docs, Google Drive/Gemini notes, Calendar), extracts decisions, maps each to the PRD page and section it changes in Confluence (space AAA1), flags conflicts, and proposes exact edits. It never edits a PRD until the owner confirms, and every edit gets a Change Log row linking to the source MoM.

## Use

The skill lives in [`.claude/skills/mom-to-prd`](.claude/skills/mom-to-prd). Open this repo in Claude Code and say "check MoMs", "update PRD from MoM" or "apply today's meeting notes". To use it in another project, copy that folder into its `.claude/skills/`.

Connectors needed (details in the [skill README](.claude/skills/mom-to-prd/README.md)): Atlassian (Confluence), Slack, Google Drive, Claude Docs; Google Calendar optional.
