# Guardrails for AI work, built in the open

I build the guardrails that let teams use AI without creating new risk: checks that run automatically, and evidence anyone can inspect.

Everything below is a personal project. None of it is a claim about production use anywhere. Each repo has a **Limits** section that says what it does not do.

## Projects

| Repo | What it is | Tests |
|---|---|---|
| [papertrader](https://github.com/builds-by-bcbabe/papertrader) | A paper-money trading agent where the AI proposes and plain code decides. Hard limits that config can tighten but never loosen, a paper-only broker client, a kill switch. No returns are claimed. | 30 |
| [skill-gate](https://github.com/builds-by-bcbabe/skill-gate) | A checker that stops an agent skill from leaking secrets or personal data before it is shared, plus a hook that blocks an agent from writing a secret into a file. Standard library only. | 11 |
| [agent-guardrails](https://github.com/builds-by-bcbabe/agent-guardrails) | An [APM](https://github.com/microsoft/apm) package that installs the scanner, a pre-write secrets hook, two PR skills and a PR review reminder hook into a coding agent with one command. The secrets hook can block a write; the review hook only reminds. | 31 |
| [lessons-loop](https://github.com/builds-by-bcbabe/lessons-loop) | Turns the corrections you type to a coding agent into reviewed rules, skills or workflows: capture, score repeats, draft, then you approve. Nothing changes without your approval. | 17 |
| [ai-rmf-agent-rules](https://github.com/builds-by-bcbabe/ai-rmf-agent-rules) | Seventeen working rules for AI coding agents mapped to the NIST AI RMF at category level, with a reason per match and the gaps stated. One person's interpretation, not a conformance claim. | 8 |

## How I build

- **The agent proposes, code decides.** Rules that matter live in code with a ceiling, not in a prompt.
- **Every number has a source.** Test counts come from a test run. If I can't trace a figure, it isn't published.
- **Limits are written down.** Each README lists what the project does not protect against.
- **Public repos are generated, then checked.** Secret and personal-data scans run before anything is published.

## Where my work fits

| Area | What it covers | Public proof |
|---|---|---|
| **Control** | Guardrails, review gates, risk checks | The two repos above |
| **Adopt** | Helping teams start using AI: training and shared tools | Experience, not code. Happy to talk it through. |
| **Deliver** | Scrum and Kanban delivery work | Experience, not code. Happy to talk it through. |

Education and portfolio work only. Nothing here is financial, legal or compliance advice.
