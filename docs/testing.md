# Testing

## What is automated
`tests/test_profile.py`, standard library only:

| Check | Why |
|---|---|
| `README.md` exists and is not empty | The profile must render |
| Required sections are present (Projects, How I build, Next) | Structure stays intact |
| Every relative link resolves to a file | No broken internal links |
| No email addresses | Contact details stay out of scrapable text |
| No phone numbers | Same |
| No leftover placeholder or to-do markers in any file | Nothing half-finished goes public |
| No absolute home-directory paths | Local paths leak usernames |
| README stays under 60 lines | Keeps the proof visible |

Run it:
```bash
python3 -I tests/test_profile.py
```

## What is checked outside this repo
The export gate runs a secret scan and a banned-terms check over every file. The banned-terms list is kept private on purpose: publishing it would reveal the very terms it guards.

## What is not automated
- **Truth of the claims.** A test can't confirm that a project does what the README says. Verify against the linked repos before publishing.
- **Test counts in the table.** These come from running each repo's own tests. Re-check them whenever a repo changes.
- **External links.** The tests don't fetch URLs. Confirm the repo links open after publishing.
- **Rendering.** Look at the profile page once after pushing.

## Before publishing
1. Run the tests above.
2. Run each linked repo's tests and compare to the table.
3. Read the export verdict file. It must say `pass`.
4. Open the rendered page.
