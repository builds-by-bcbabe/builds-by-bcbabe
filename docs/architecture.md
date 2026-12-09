# Architecture

There is no runtime. This repo is documents plus one test file.

## Layout
```
README.md          the public profile (GitHub renders it on the profile page)
CLAUDE.md          rules for an AI agent or contributor changing this repo
LICENSE            MIT
docs/
  design.md        goals, audience, wording decisions
  architecture.md  this file
  testing.md       what is checked and how
  security.md      what must never appear, and the gates
  planning.md      status and next steps
tests/
  test_profile.py  standard-library checks on the README and links
.gitignore
```

## How it is produced
The files are generated from a private source by an export script. The script copies them, runs the tests, a secret and personal-data scan and a banned-terms check, and writes a verdict. A failed check stops the run. The generated copy is not edited by hand: a change belongs in the source and is regenerated.

## Why a generated copy
Version history is a leak surface. The private working history can contain identifiers that must not be public, so the public repo starts with a clean history and a no-reply commit identity.

## Dependencies
None at runtime. Tests use only the Python standard library. No network access during build or test.

## Relationships
- The README links to other repos under the same handle. A link is added only after that repo exists.
- The README states test counts. Those numbers come from the linked repos' own test runs, not from this repo.

## Failure modes
| Failure | Effect | Guard |
|---|---|---|
| Link to a repo that is not published | Visible 404 on the profile | Publish the linked repos first, the profile last |
| A number changes in a repo, README goes stale | Claim no longer matches proof | Re-run the repos' tests and update the table together |
| An identifier slips in | Privacy leak | Scans and banned-terms check in the export gate |
