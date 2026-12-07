# Reviewer fixtures

[Fixture file](cases.json). All records and subjects are synthetic. Give an agent the scenario only, then open the key and score against it. Record exact model, method commit, verdict, accessed evidence, common origins, counterevidence and shortcomings. Do not count multiple runs by the same producer as independent validation. The six fixtures have reference outcomes; cross-agent trials are not yet reported.

Structural check: `python3 scripts/check.py` (requires Python jsonschema). It validates fixture structure and the example’s schema and references, not claims or model performance.
