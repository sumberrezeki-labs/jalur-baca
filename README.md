English | [Bahasa Indonesia](README.id.md)

# Jalur Baca

A legitimate escalation ladder for AI-agent web reading: official APIs
first, light fetch, search indexes, the built-in browser, the user's
own browser with rate guards, human takeover — and a declared-closed
verdict for sites that refuse agents. No verification evasion, no
routing changes.

## What this is

`SKILL.md` in this repo is a ready-to-use agent skill. It defines a
seven-rung ladder an agent climbs whenever a web reading or research
task is blocked by a site's fences — data-center IP refusals, failed
fetches, rate limits, or bot-verification challenges such as
Cloudflare Turnstile:

1. **Official connectors/APIs** — data through its official route
   (the user's OAuth/key), never scraping.
2. **Light text fetch** — page text plus structured data
   (OpenGraph/JSON-LD/microdata), no full browser.
3. **Search indexes & web archives** — indexed, cached, and archived
   copies for pages that refuse a direct visit.
4. **The agent's built-in cloud browser** — dynamic pages, clicks,
   forms, and the agent's own saved logins. The highest rung that
   background and scheduled tasks may reach.
5. **The user's own device browser** — the user's real IP, device,
   and session, under a mandatory rate guard (human-like volume,
   ±20 pages per task guideline, no mass scraping).
6. **Human takeover** — verification challenges are solved by the
   user in their own browser, or the user shares the content. The
   agent never solves or evades bot verification.
7. **An equivalent alternative source, or declare it closed** — a
   site that refuses AI agents is not routed around; its refusal is
   the final answer.

Hard guards: no network/proxy/DNS/route configuration changes, no
third party in the traffic path, no verification-evading tools, and
every provider refusal or 429 stops that scope.

The ladder is paired with a **per-site playbook**
(`catatan-situs.md`): before climbing, check which route already
worked for that site; after every outcome, update the record. A route
that fails twice is marked and not retried blindly.

## Files

- `SKILL.md` — the skill (English).
- `SKILL.id.md` — the same skill in Bahasa Indonesia.
- `catatan-situs.md` — the per-site playbook, pre-filled with entries
  verified in real use (December 2026).
- `templates/catatan-situs.md` — a blank playbook template.
- `tools/periksa_catatan.py` — a stdlib-only validator that checks a
  playbook file: every entry must carry Situs (site), Jalur (route),
  Status (one of terbuka / terbuka sebagian / tertutup), Terakhir
  diverifikasi (last verified), and Catatan (notes).
- `tests/` — unit tests for the validator.
- `NOTICE.md` — origin and design notes.

## Install

Copy `SKILL.md` (or `SKILL.id.md`) into your agent's skills directory
under the name `jalur-baca`, together with `catatan-situs.md`, or keep
this whole repo as the skill folder. No dependencies, nothing to run
at install time — the skill is a procedure document.

## Usage

Validate a playbook:

```bash
python tools/periksa_catatan.py catatan-situs.md
# OK: 6 entri situs lengkap di catatan-situs.md
```

Run the tests:

```bash
python -m unittest discover -s tests -v
ruff check tools tests
ruff format --check tools tests
```

## Honest limits

- The ladder arranges **legitimate** access; it does not promise
  every site can be read. Some sites are closed to agents, and the
  correct outcome for them is a closed report.
- Rungs 5–6 depend on the user's presence; without the user, the
  ladder effectively stops at rung 4.
- Content from indexes/archives can be stale; capture dates must be
  stated for fast-changing facts.
- The validator checks that playbook entries are **complete**, not
  that their contents are true — truth comes from actually running
  the ladder and recording the outcome.

## Licence

Apache-2.0. See `LICENSE`. The origin of this design — a legitimate
alternative to a verification-evading skill we rejected — is in
`NOTICE.md`.
