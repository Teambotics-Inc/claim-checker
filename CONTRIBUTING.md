# Contributing to Claim Checker

**You do not need to know Git to contribute.** Most contributions here are claims, evidence, corrections, and questions — not code.

You also do not need the desk to run a check. Claim Checker is a method with agent instructions: point your own AI agent at this repository (start with `AGENTS.md`) and it will run the Standard for you. The doors below are for contributing to the shared record — the desk's case studies, corrections to published audits, and subjects for future audits.

## The four doors

Use the issue forms — they ask exactly what an audit needs:

1. **Submit a claim to audit** — a claim-maker said something checkable, in public: a company, organisation, fund, public body, or public figure. Give us the claim verbatim and where it appeared.
2. **Send evidence or a correction** — documents, links, screenshots, first-party records. Evidence *against* our published findings is especially welcome.
3. **Suggest a subject** — nominate the next audit subject (any claim-maker, not only companies), and say why.
4. **Challenge an audit** — every published audit ends with a link to this form, pre-filled with the audit ID. Challenges are appended to the audit as dated errata. Audits are never silently edited.

## Public submissions only

[GitHub issue forms](https://github.com/Teambotics-Inc/claim-checker/issues/new/choose) require a GitHub account and are publicly visible. Do not post confidential material, private evidence, contact details, or identifying details about private individuals. Do not use these forms for claims about private individuals. For a non-public first contact, email [hello@teambotics.app](mailto:hello@teambotics.app?subject=Claim%20Checker) with a short, non-sensitive summary. Do not send confidential files or identifying details in the first message. Ask about a safer way to share them. Ordinary email is not a secure or anonymous tip line; emailing the desk does not make an independent audit a TeamBotics publication.

For tooling changes, cite the method or schema issue the pull request serves. For a first contribution, see the [ledger schema](schema/ledger.schema.json) and [eval fixtures](evals/README.md).

## Ground rules for everyone

- Quote claims verbatim. Paraphrase is where claims go to become unfalsifiable.
- Label what you know: witnessed it, read it, inferred it, or heard it. We keep those separate; please don't blend them on the way in.
- No doxxing, no private data about individuals. Public claims are the subject — whoever made them; private lives are not.
- Declare your interest. If you have a relationship with a subject you are submitting claims or evidence about — employee, investor, competitor, or a personal dispute — say so in the submission. Declared interests are recorded, not punished; undeclared ones undermine the record.
- Corrections beat pride. If you were wrong in a submission, say so in the thread — it makes the record stronger, and it is the whole ethic of this place.

## Versioning (maintainers)

Any change to `docs/STANDARD.md` ships with a CHANGELOG entry and a new annotated tag `standard-vX.Y.Z` on the commit that contains it. Patch: wording that does not change what an auditor must do. Minor: a new or changed requirement. Major: changes to the verdict vocabulary or publication gates. An audit cites the version and the exact commit.
