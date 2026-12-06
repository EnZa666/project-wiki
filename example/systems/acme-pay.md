---
type: System
title: Acme Pay
description: Payment provider that tokenises saved cards for the Checkout team.
tags: [systems, payments]
generated: { by: claude-code/example, at: 2026-01-15T09:10:00Z }
sources:
  - url: https://example.invalid/acme-pay/docs
    author: process:vendor-docs
stale_after: 2026-02-14
status: stable
---

Used for card tokenisation in the [Checkout revamp](/projects/checkout-revamp/index.md). See [card tokenisation](/projects/checkout-revamp/decisions/card-tokenisation.md) for why tokens are stored per customer.

Any team can raise a change request with the provider. That process lives here, not in a project folder, because it is not specific to one project.
