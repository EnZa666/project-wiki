---
type: Decision
title: Card tokenisation
description: Why saved cards are stored as provider tokens, scoped per customer, and where the sources disagree.
tags: [checkout, decision, payments]
generated: { by: claude-code/example, at: 2026-01-15T09:40:00Z }
sources:
  - url: https://example.invalid/jira/browse/CHK-101
    author: human:alex-morgan
  - url: https://example.invalid/mail/thread/abc123
    author: human:provider-support
stale_after: 2026-02-14
status: active
---

Saved cards are stored as tokens from [Acme Pay](/systems/acme-pay.md). This page is synthesised from two sources, so it lives in `decisions/` and not in `epics/` or `emails/`.

- Epic: [CHK-101 Saved cards](/projects/checkout-revamp/epics/chk-101-saved-cards.md) says tokens are held per customer.
- Thread: [Token scope question](/projects/checkout-revamp/emails/token-scope-question.md) says a token is valid per merchant.

> **Known inconsistency:** the epic describes per-customer tokens and the provider's reply describes per-merchant tokens. The provider's reply is authoritative because the provider issues the tokens. Both statements are verbatim in their sources. The epic needs correcting; until it is, treat per-merchant as the rule.
