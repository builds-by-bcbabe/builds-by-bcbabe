# Security and privacy

## Threat model
This is a public document, so the risk is not an attacker breaking in. It is the owner publishing something they didn't mean to: an identifier, a secret, a claim they can't back up.

## What must never appear
- Real names, email addresses, phone numbers, home addresses.
- Employer or client names, internal tool names, pay or compensation.
- Family or health details.
- Tokens, keys, passwords or one-time codes.
- Claims about experience, titles, team sizes or outcomes the owner hasn't confirmed.

## Controls
| Control | What it does |
|---|---|
| Generated copy with no private history | Old commits can't leak identifiers |
| No-reply commit identity | Public commits show the handle and a GitHub no-reply address only |
| Secret and personal-data scan | Fails on keys, home paths, emails and phone numbers |
| Banned-terms check | Fails on private terms kept in a local list outside this repo |
| Tests in `tests/test_profile.py` | Generic email, phone and path checks that ship with the repo |
| Explicit publish step | Nothing is pushed until the owner says so |

## Publishing order
1. Linked repos are checked and pushed first.
2. This profile repo is pushed last, after its links resolve.

## Account hygiene
- Keep email addresses private in GitHub settings and block command-line pushes that would expose one.
- Use two-factor authentication.
- Review authorized OAuth apps from time to time and revoke any that aren't recognised.

## Reporting a problem
If something here exposes information it shouldn't, open an issue on this repo or contact the owner through the profile. Don't include the sensitive detail in the report.

## Not covered
This repo gives no legal, compliance or financial advice. Linked projects state their own limits.
