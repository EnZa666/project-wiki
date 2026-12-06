# Project wiki

An agent-maintained project wiki: one place where decisions, specs, email threads and Jira epics are written down with their sources, so claims and decisions can be checked against evidence.

## Status

This describes a project wiki I built and ran for a former employer. This repository is a recreation of it:

- It contains no content, names, vendors, links or documents from that employer. The example bundle is invented.
- The wiki follows the Open Knowledge Format (OKF) v0.2, which I adopted rather than wrote. The specification itself is not copied here.
- I maintained it myself and used it as my working memory for a delivery team. I shared its contents with the team in meetings when they needed the history of a decision.

## What it replaces

Project knowledge sat in Jira epics, email threads and Google Docs. To answer "why did we decide this" or "who owns this system", I had to search all three and reconcile them by hand. Now the agent ingests each source once, writes a short concept page that cites it, and links the pages to each other.

## What it gave me

A single source of information from which I could challenge claims, decisions and evidenced direction. Every statement links back to its primary source, so a disagreement can be settled by reading the source, not by memory.

It also made recall fast. In meetings I could restate a decision, its history and its owner, and point to the source, without hunting through inboxes. I never measured the time saved, so I don't claim a figure.

## What made it hard

- **Sources disagree.** The agent flags both sides in place, says which is authoritative and why, and links the evidence. Before it declares a contradiction, it checks the primary text rather than its own paraphrase.
- **Knowledge goes stale.** Time-sensitive pages carry a review-by date, about 30 days out.
- **Not everything is confirmed.** Unconfirmed facts are marked provisional, and the hedge is removed once a source confirms them.
- **Nothing may be invented.** If a thread was too large to read in full, the page says so.
- **Restructures break links.** Every link is absolute from the bundle root. A link check covers both absolute and relative links.
- **Large threads and noisy Jira issues.** Ingestion notes explain how to read a very large email thread without loading the whole reply chain, and which Jira fields to keep.

## Workflow

```mermaid
flowchart TD
    A["Jira epics and issues"] --> D
    B["Email threads"] --> D
    C["Google Docs and specs"] --> D
    D["Agent ingests one source<br/>and writes a concept page"]
    D --> E["Page cites its primary source,<br/>the agent and the time"]
    E --> F{"Sources disagree?"}
    F -->|yes| G["Flag both sides in place<br/>and say which is authoritative"]
    F -->|no| H["Cross-link the page<br/>both ways"]
    G --> H
    H --> I["Run the frontmatter<br/>and link checks"]
    I --> J["Append a dated entry to log.md"]
    J --> K["Ask the wiki: challenge a claim,<br/>trace a decision, find an owner"]

    classDef human fill:#fff4d6,stroke:#b8860b,color:#000
    class K human
```

## Layout

The wiki is organised by entity type, not by where the information came from:

- `people/`: individuals and teams.
- `systems/`: platforms and vendors the team depends on.
- `projects/<project>/`: one folder per initiative, split by source type: `epics/`, `specs/`, `emails/` and `decisions/`. `decisions/` holds pages synthesised from several sources.

Each folder has an `index.md`, and `log.md` records every change. See [AGENTS.md](AGENTS.md) for the rules an agent follows, and [example/](example/) for a small invented bundle.

## Checks

Both scripts need only Python 3 and take the bundle folder as an argument.

```powershell
python scripts/validate_frontmatter.py example
```

```powershell
python scripts/check_links.py example
```
