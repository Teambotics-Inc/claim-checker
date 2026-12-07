# Claim Checker

**An open, auditable claim-verification method — built for journalists, usable by anyone with an AI agent.**

Claims get published every day — user counts, money "introduced," revenue run-rates, partnership announcements, fundraising stories — by companies, funds, public figures, and individuals. Almost nobody checks them. Claim Checker is a method, and the agent instructions that run it, for checking a public claim against what the record actually supports.

## Quick start

Paste this into your agent:

> Read AGENTS.md and docs/STANDARD.md at https://github.com/Teambotics-Inc/claim-checker. Check this exact public claim: “[claim]”. It was published at [URL] on [date, if known]. Run a quick check for private use. Return the verdict, evidence, counterevidence and limits in the ledger template. Do not contact anyone or publish.

**Quick check** is private triage, not a full audit. For a publishable **full audit**, ask for the full workflow and arrange independent review and documented editorial approval. See [workflow](docs/WORKFLOW.md).

Capture verbatim → group evidence by origin → look for counterevidence → assign verdicts → for publication only, complete independent review, right of reply, harm review and approval.

## What an audit looks like

Every audit Claim Checker's method produces is:

- **Evidence before narrative** — claims are atomic records with provenance, captured verbatim, before any analysis is written.
- **Independence-grouped** — fourteen outlets rewriting one press release count as one source, not fourteen corroborations.
- **Contradiction-tested** — every material thesis gets a dedicated falsification pass.
- **Verdict-honest** — each claim resolves to exactly one of *confirmed*, *partially corroborated*, *self-reported only*, *unverifiable by design*, or *contradicted*. "We could not verify this" is a publishable result, never a gap to be smoothed over.
- **Checked by someone who didn't produce it** — generator ≠ validator is structural: an independent agent or human re-checks the verdicts before the audit is treated as checked, and the audit says on its face who reviewed it — or that nobody did.
- **Fair before publication** — the subject sees the verbatim claims and draft verdicts and gets a window to respond, before anything is published; the response runs in the audit.
- **Longitudinal** — audits are never overwritten. Updates produce "What Changed?" deltas, so claims are tracked over time, not summarised once and forgotten.
- **Score-free** — no universal hype score. Precision without methodology is the disease, not the cure.

## Presentation: StoryTeller is the default output

The audit ledger is the evidence record. Its default **presentation** is a **[StoryTeller](https://github.com/Teambotics-Inc/StoryTeller)** story: one self-contained, explorable HTML file — a sourced graph of the claims, verdicts, and evidence, with contradictions shown standing side by side, inferences drawn dashed, and open leads left visibly open. Following `AGENTS.md` here will instruct your agent to build one for every audit, following StoryTeller's own `AGENTS.md`. The rules binding every presentation to the ledger are in [`docs/OUTPUT-CONTRACT.md`](docs/OUTPUT-CONTRACT.md).

## Next Questions: the audit ends with a map

Every audit closes with **Next Questions** — the generating agent's ranked list of follow-up questions and next digs, each tied to a claim, flag, or unresolved lead in that audit. You pick where to dig; the agent continues from the context the audit already built. Spec: [`docs/NEXT-QUESTIONS.md`](docs/NEXT-QUESTIONS.md).

## Optional: the story in minutes (Gemini Notebook)

Proof and storytelling are different jobs. The ledger is the proof; the StoryTeller story is its navigable presentation. If you have **Gemini Notebook (NotebookLM)**, your agent can also assemble an optional **Notebook pack** from the audit — the ledger, the story record, a timeline document, and the audit's key source links — from which Notebook generates short video or audio explainers and answers cited questions about the pack in chat. It's how you grasp the story in minutes and get ideas for telling it; anyone who wants to challenge the story still digs in the ledger, where the citations live. Notebook output is never evidence, the method never depends on it, and the offer happens once, at hand-back. Spec: [`docs/NOTEBOOK-PACK.md`](docs/NOTEBOOK-PACK.md).

## Worked example

Start with the [synthetic audit](examples/synthetic-acme/ledger.md), its [StoryTeller view](examples/synthetic-acme/index.html) and [Next Questions](examples/synthetic-acme/next-questions.md). No real subject or finding is represented. The [ledger template](templates/ledger.md), [JSON schema](schema/ledger.schema.json), [eval fixtures](evals/README.md) and [limits](docs/LIMITATIONS.md) are in this repository.

## You do not need to know Git to contribute

Most contributions here are not code. They are claims, evidence, corrections, and questions — and public material can be submitted through the [public issue forms](https://github.com/Teambotics-Inc/claim-checker/issues/new/choose). Do not post confidential evidence or identifying details about private people:

- **Submit a claim to audit** — someone said a number, in public. Send it.
- **Send evidence or a correction** — including evidence against our own findings. Especially that.
- **Suggest a subject** — nominate the next audit.
- **Challenge an audit** — every published audit links a correction form pre-filled with its ID. Corrections are appended as a dated errata log; audits are never silently edited.

For non-public first contact, email [hello@teambotics.app](mailto:hello@teambotics.app?subject=Claim%20Checker) with a non-sensitive summary. Ordinary email is not a secure or anonymous tip line.

See [CONTRIBUTING.md](CONTRIBUTING.md) and [FEEDBACK.md](FEEDBACK.md). The developer path is in there too — it just comes second, on purpose.

## The method

The Standard, the audit battery, and the evidence rules live in [`docs/`](docs/), along with the [journalism direction](docs/JOURNALISM-DIRECTION.md) and the [output contract](docs/OUTPUT-CONTRACT.md). Who runs the desk, who holds editorial control, and how the desk is funded: [`docs/FUNDING-AND-ORGANISATION.md`](docs/FUNDING-AND-ORGANISATION.md). The system's analytical spine descends from Moat Observer, an auditable competitive-intelligence research agent: same evidence store, same contradiction engine, same refusal to manufacture precision — aimed at claims instead of moats.

## Status

Claim Checker is free to use and free to challenge, permanently. TeamBotics publishes the method, not the findings of independent users. The people or organisations running, verifying and publishing an independent audit are responsible for their own work and publication decisions. Using the method or contacting TeamBotics does not constitute TeamBotics review or endorsement. The desk is accountable for its own publications.
