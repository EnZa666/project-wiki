# Agent instructions: maintaining this wiki

Read this before adding, restructuring or cleaning up content in a bundle.

## Layout

Organise by entity type, not by where information came from:

- `people/`: individuals (`type: Person`) and teams (`type: Team`).
- `systems/`: platforms and vendors (`type: System`). Not the team's own internal architecture.
- `projects/<project-slug>/`: one folder per initiative.

Inside a project folder, split by source type:

- `epics/`: one Jira epic per file (`type: Jira Epic`). A superseded epic stays, with `status: deprecated` and a closure note. Never delete or move it.
- `specs/<doc-slug>/`: a requirements document split section by section (`type: Specification`). Each page's `resource` points at that section's own heading anchor.
- `emails/<topic-slug>/`: decision history grouped by topic (`type: Email Thread`), one page per thread or tight cluster.
- `decisions/`: pages synthesised from several sources, not transcribed from one (`type: Decision` or `type: Domain Model`).

Rule of thumb: transcribing one source goes in that source's folder. Synthesising across several goes in `decisions/`. Something general that appears in only one project's thread belongs in `people/` or `systems/`, not in a project file.

## Conventions

- Every page has `type`, `title`, `description`, `tags` and `generated: { by: <agent>/<version>, at: <ISO datetime> }`.
- `sources` cites the actual primary source: a Jira issue URL, an email thread link or a document URL with a heading anchor. `author` uses the `human:` or `process:` convention.
- Use absolute links from the bundle root, such as `/projects/checkout-revamp/index.md`. Never use relative links between concepts, because a restructure breaks them silently.
- Set `stale_after` on anything time-sensitive. The house default is about 30 days after ingestion.
- Do not invent detail. If a source was too large to read in full, say so on the page.
- Link both ways: when A depends on or explains B, link from A and add a backlink on B.

## Contradictions

When two sources disagree, do not pick one and discard the other. Flag both in place with a `> **Known inconsistency**` callout, say which source is authoritative and why, and link the evidence. Before declaring a contradiction, check it against the primary source text, quoting it, and not against your own paraphrase.

## Provisional data

If something cannot be confirmed against an authoritative source, such as a reporting line, say so on the page. When the confirming source arrives, update the page and remove the hedge.

## Ingesting

- **Email:** search for the thread, then read that thread. If a thread is too large to load, save it to a file and extract each message's lead paragraph, stopping at the first quoted-reply marker.
- **Jira:** read the issue with all fields, then keep only the summary, description, status and resolution, reporter and creator, comments and issue links. Most custom fields are empty boilerplate.
- **Documents:** use the document's own contents list to build a heading-anchor URL for each section.

## Before finishing any batch of edits

1. Run `python scripts/validate_frontmatter.py <bundle>`. Every page except `index.md` and `log.md` needs frontmatter with a non-empty `type`.
2. Run `python scripts/check_links.py <bundle>`. It checks both absolute and relative links.
3. Append a dated entry to `log.md` describing what changed.

## Who decides

The wiki's owner decides before you change the top-level folders, assert anything about organisation structure as fact, or delete a page instead of deprecating it.
