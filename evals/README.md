# Source-backed reviewer fixtures

Eight fictional cases exercise research behaviour as well as verdicts. All five verdicts appear. Each case has a brief and source pages; all subject and source records are invented. The grader keys are separate, but not secret. A blind run requires an isolated copy of the allowed files, not a link to this repository.

See [Running the fixtures](RUNNING.md). When adding a case, use a new case directory, put a reserved synthetic URL in the opening front matter of each source, and add a matching key under `keys/`. Keep the key, rubric, expected answer and other cases out of the agent packet. Do not count repeated runs from the same producer as independent validation.

`python3 scripts/check.py` checks the fixture structure and bundled ledger. It does not establish the truth of claims or measure model performance. No cross-agent results are reported.
