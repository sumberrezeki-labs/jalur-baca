---
name: jalur-baca
description: "A legitimate escalation ladder for AI-agent web reading and research: official connectors/APIs first, light text fetch, search indexes and web archives, the agent's built-in cloud browser, the user's own device browser under rate guards, human takeover for verification challenges, and a declared-closed verdict for sites that refuse agents. No bot-verification evasion, no network/proxy configuration changes, no third party in the traffic path. Use when a site blocks the agent's browser, refuses a fetch, or throws a verification challenge."
---

# Jalur Baca — keep reading the web, using only legitimate routes

Many sites put up fences: data-center IPs are refused, dynamic pages
fail to load, or a bot-verification challenge (such as Cloudflare
Turnstile) stops the agent's browser mid-task. Third-party tools offer
a shortcut — rerouting the connection or evading the verification.
This skill is the opposite answer: the same function (the reading task
still gets done) is achieved by **arranging the legitimate surfaces we
already have** into one official escalation ladder, complete with
guards and stop rules.

The principle: what makes this route safe is not the technology, it is
**the order and the guards**. Always start at the lightest, most
official rung; climb one rung only when the previous one failed or was
not enough; and stop honourably instead of routing around a refusal.

This skill was written from scratch. The ladder and its guards are our
own design, dissected with the Gemini API as a second reviewer
(9 Dec 2026), and built as the legitimate alternative to a
verification-evading skill we rejected on the same day.

## When to use it

- A web reading/research task fails because a site blocks, refuses a
  fetch, rate-limits, or throws a verification challenge.
- A task needs content from a site known to be hard for agents
  (social-media sites, login-walled sites, bot-fenced sites).
- Before opening any browser at all for a site that has an official
  route (connector/API) — rung 1 always comes first.

## When NOT to use it

- The content is already available from memory, notes, or a verified
  source — no need to open the web.
- The site is already recorded as **closed** in the playbook and
  nothing has changed — report it closed; do not climb the ladder
  again.
- The task is acting, not reading (buying, posting, changing data) —
  that belongs to the relevant skill and approval gate, not to this
  ladder.

## The escalation ladder

Climb **one rung at a time**. Before climbing for a known site, check
the per-site playbook (`catatan-situs.md`) first: a proven route is
used directly, and a route that has failed twice is not retried
blindly.

### Rung 1 — Official connectors/APIs

Use the user's official routes first: the Instagram, Facebook, Gmail,
Google Drive, and GitHub connectors, the Gemini API, and similar.

- Data flows through its official route (the user's OAuth/key), not
  scraping.
- This is the lightest, most stable rung, and it never touches the
  site's fences at all.

### Rung 2 — Light text fetch

Fetch the page content as text without a full browser: the page text
plus its structured data (OpenGraph, JSON-LD, microdata).

- Many sites that refuse browsers do not block basic text/metadata
  retrieval.
- Suits articles, product pages, and public profile pages.

### Rung 3 — Search indexes & web archives

When a direct visit is refused, use search-engine indexes, caches, and
public archives (such as open web archives) for the same content.

- Tell the user the content came from an index/archive, with its
  capture date when available — archived content can be older than
  the live page.

### Rung 4 — The agent's built-in cloud browser

The agent's built-in cloud browser for dynamic pages: clicks, forms,
scrolling, and the agent's own saved logins.

- This is the highest rung that **background and scheduled tasks**
  may reach (see the hard guards below).
- Respect the site's rate limits; do not repeat a request that has
  already been answered with a refusal.

### Rung 5 — The user's own device browser

The browser on the user's own device (the in-app browser on the
user's phone): the user's own real IP, device, and session. This is
the legitimate version of a "local route" — not a reconfigured route,
but the user's browser as it is.

- **The rate guard is mandatory on this rung** (see hard guards).
- Stop immediately when a verification challenge appears; do not push
  through and do not evade it — hand over to rung 6.

### Rung 6 — Human takeover

The verification challenge is solved by the **user themselves** in
their own browser, or the user shares the needed content/link. The
agent then continues from the same point.

- The agent **never** solves, bypasses, or evades bot verification
  with any tool, extension, service, or route.
- Takeover always happens on the user's initiative and presence; the
  agent may not design a task that depends on takeover without the
  user's approval in advance.

### Rung 7 — An equivalent alternative source, or declare it closed

When every legitimate rung is exhausted:

- Find an **equivalent alternative source** (another site, an official
  document, a press release, open data) and tell the user about the
  substitution.
- If there is no equivalent, declare the site **closed to agents**
  and report it using the report format below. A site that states it
  refuses AI agents is not routed around — its refusal is the final
  answer, not an obstacle to find a gap in.

## Hard guards

These guards are non-negotiable and are not weakened by a general
approval; the only exceptions are the ones written here.

- **Rate guard on the user's browser (rung 5).** Human-like volume:
  pause between pages, a guideline maximum of ±20 pages per task in
  the user's browser unless the user explicitly asks for more; no
  mass scraping through the user's device/IP under any circumstances.
  Aggressive automation in a local browser can still burn the
  reputation of the user's home IP and violate a site's terms — that
  is exactly what this guard prevents.
- **Background tasks stop at rung 4.** Scheduled tasks and background
  work stop at rung 4 at the latest, then report. Such tasks may not
  depend on takeover and may not wake the user up for a CAPTCHA.
- **No route changes.** Never change network, proxy, DNS, or
  connection-route configuration; never install verification-evading
  extensions/skills/services; never place any third party in the
  traffic path.
- **Respect refusals and rate limits on every rung.** A 429 reply or
  a rate-limit signal from any provider means stop for that scope —
  do not repeat it through another rung, tool, or route at the same
  rate.
- **The user's session is not borrowed silently.** Rungs 5–6 only run
  when the user knows and approves that the task uses their browser
  and session.

## The per-site playbook

The companion file `catatan-situs.md` is this ladder's operational
memory. Its maintenance rules:

- **Check before climbing.** For a known site, the playbook decides
  the starting rung; do not start from zero.
- **Update after every outcome.** Record the route that worked or
  failed, the verification date, and the limits/notes encountered.
- **Twice-failed means marked.** A route that fails twice for the
  same site is marked in the playbook and not retried blindly; retry
  only when circumstances change (for example the user has logged in,
  or the site changed its policy), and state the change.
- **Mandatory entry format:** Situs (site), Jalur (the route that
  worked; write "—" if none yet), Status (`terbuka` / `terbuka
  sebagian` / `tertutup` — open / partly open / closed), Terakhir
  diverifikasi (date last verified), Catatan (notes). Completeness
  can be checked with the `tools/periksa_catatan.py` validator in
  the Jalur Baca repo.

## Blocked-site report format

When the ladder stops before the content is obtained, report to the
user:

- **Site** — the address/domain targeted and what content was sought.
- **Rungs tried** — which rungs were climbed and each one's outcome
  (refused, verification challenge, rate limit).
- **Where it stopped** — the last rung and the reason for stopping.
- **Options for the user** — takeover (rung 6), the proposed
  alternative source, or postponing/cancelling the task.

## Honest limits

- This ladder arranges **legitimate** access; it does not promise
  every site can be read. Some sites are simply closed to agents,
  and the correct final outcome for such a site is a closed report.
- Rungs 5–6 depend on the user's presence; without the user, the
  ladder effectively stops at rung 4.
- Content from indexes/archives (rung 3) can be stale; for
  fast-changing facts, state the capture date or cross-verify.
- The rate guard is a caution guideline, not a pass guarantee: a
  site can still refuse, and that refusal is respected.
