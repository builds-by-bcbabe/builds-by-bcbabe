# CLAUDE.md

This repo is a GitHub profile README plus the docs that explain how it is kept honest. It has no application code.

## Read first
`README.md` (the public profile), then `docs/design.md`. Architecture, tests, security and planning each have a file in `docs/`.

## Rules for any change
1. **No personal identifiers.** No real names, email addresses, phone numbers, employers, clients, locations of residence, pay or family details. The only identity is the GitHub handle.
2. **Every number is traceable.** A figure in `README.md` must come from a test run in the repo it describes, and the docs name where it came from. If you can't point to the source, leave the figure out.
3. **Claims match the repos.** Say a project does something only if its README does. Say what it doesn't do in the same breath where that matters.
4. **No unverified claims about experience.** Don't add titles, team counts, outcomes or credentials. Those are added only when the owner supplies the exact wording.
5. **No secrets.** Never write a token, key or password into any file.
6. **Promote only finished work.** No planned, in-progress or "working toward" items, and no courses or credentials still in progress.
7. **Education and portfolio work only.** Keep the disclaimer. Don't add anything that reads as financial, legal or compliance advice.

## Check before you finish
```bash
python3 -I tests/test_profile.py
```
It must pass. Report what you checked and what you did not.

## Don't
- Push, publish, or change repo visibility without the owner saying so.
- Add links to repos that don't exist yet.
- Rewrite the positioning line. It is the owner's wording.
