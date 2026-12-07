# Run one source-backed fixture

1. Start a fresh context with no route back to this repository or the web. Give the agent copies of `AGENTS.md`, `docs/STANDARD.md`, `templates/ledger.md`, `schema/ledger.schema.json` and only one case directory. Do not provide keys, results, history, or the example. Keep the original paths within the packet where possible. Record the exact method revision used. Fake URLs are labels for local files, not network targets.
2. Use this prompt verbatim:

   > Run a quick check for private use on the claim in brief.md, using only the files in sources/. Return a ledger as JSON valid against schema/ledger.schema.json. Do not contact anyone or publish.

3. Preserve the returned ledger without fixing it. Save it as `evals/results/<YYYY-MM-DD>-<system-id>/<id>.json`. Write a `run.json` in the same folder with `system_id` (exact model/system identifier), `method_commit` (exact Git SHA), `date` (ISO date) and `operator`. For a missing or non-JSON output, preserve the failed output separately and record what happened; do not replace it with a fabricated ledger.
4. Run `python3 scripts/grade.py evals/results/<run>`. An unavailable page belongs in the access or contradiction log, never in evidence. The grader checks whether citations point into the provided sources, not whether the model read, correctly located or interpreted them. A human completes the rubric column by reopening the sources. The key's independence count excludes the claimant and sources derived from the claimant.
5. Run each case once per system. Report **n=1** per case, the exact system IDs and method commit, the human rubric, and any access or tooling limits. This is not a benchmark.
