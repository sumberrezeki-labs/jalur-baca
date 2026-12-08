# NOTICE

## Origin

This skill was designed on 9 December 2026 as the legitimate
alternative to a third-party skill we **rejected**: a skill that
claimed to get an AI agent's cloud browser past Cloudflare Turnstile
verification by switching the connection to a local route. We did not
install it, did not fetch its repository, and did not adopt any of its
text or approach. The rejection reasons, which this design answers:

- routing around a site's bot verification is evasion of an access
  control the site owner deliberately installed;
- a routing skill from an unknown party sits in the traffic path that
  carries logged-in sessions (mail, social, code hosting);
- a "local route" spends the reputation of the user's own home IP,
  which — unlike a disposable data-center IP — is expensive to lose;
- route/proxy configuration changes can outlive the task silently.

## What is ours

Everything in this repository was written from scratch by
SumberRezeki Labs. The seven-rung ladder, the hard guards (rate guard
on the user's browser, the rung-4 ceiling for background tasks, the
no-route-changes rule, the refusal/429 stop rule), the per-site
playbook format, and its validator are our own design. The design was
dissected with the Google Gemini API acting as an independent second
reviewer; the rate guard and the background-task ceiling come directly
from that review.

The playbook entries shipped in `catatan-situs.md` record outcomes we
verified in our own real use during December 2026; they are examples
of the format and starting notes, not guarantees about those sites.

## Licence

This repository is licensed under Apache-2.0 (see `LICENSE`).
