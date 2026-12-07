"""Validate the bundled example and eval/reference consistency, not truth."""
import hashlib
import json
from eval_support import ROOT, SCHEMA, VALIDATOR, VERDICTS, brief_claim, case_paths, load, source_urls, synthetic_url

VALIDATOR.check_schema(SCHEMA)
example = load("examples/synthetic-acme/ledger.json")
VALIDATOR.validate(example)
digest = example.pop("snapshot_hash")
assert hashlib.sha256(json.dumps(example, sort_keys=True, separators=(",", ":")).encode()).hexdigest() == digest
claims = {row["id"] for row in example["claims"]}
evidence = {row["id"] for row in example["evidence"]}
assert len(claims) == len(example["claims"]) and len(evidence) == len(example["evidence"])
assert sorted(x["claim_id"] for x in example["assessments"]) == sorted(claims)
for item in example["assessments"]:
    assert set(item["supporting_ids"] + item["contrary_ids"]) <= evidence
for item in example["relations"]:
    assert {item["from_id"], item["to_id"], *item["support_ids"]} <= claims | evidence
assert {x["claim_id"] for x in example["contradiction_pass"]} == claims
cases = case_paths()
ids = {case.name for case in cases}
assert ids and {path.stem for path in (ROOT / "evals/keys").glob("*.json")} == ids
coverage = set()
for case in cases:
    urls = source_urls(case)
    assert brief_claim(case), case
    assert not case.is_symlink(), case
    assert all(not path.is_symlink() and "expected_verdict" not in path.read_text(encoding="utf-8").lower()
               for path in case.rglob("*") if path.is_file()), case
    key = load(f"evals/keys/{case.name}.json")
    assert key["id"] == case.name and key["expected_verdict"] in VERDICTS, case
    assert type(key["independent_groups"]) is int and 0 <= key["independent_groups"] <= len(urls), case
    assert key["must_cite_only"] == ["sources/*"], case
    assert all(synthetic_url(url) and url not in urls for url in key["must_not_cite"]), case
    assert key["checks"] and all(isinstance(note, str) and note.strip() for note in key["checks"]), case
    coverage.add(key["expected_verdict"])
assert coverage == VERDICTS
print(f"PASS: ledger schema, hash and references; {len(cases)} source-backed fixtures cover all five verdicts.")
