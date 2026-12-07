"""Validate the bundled example and eval/reference consistency, not truth."""
import hashlib
import json
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

root = Path(__file__).resolve().parents[1]
def load(path):
    return json.loads((root / path).read_text())

schema = load("schema/ledger.schema.json")
Draft202012Validator.check_schema(schema)
validate = Draft202012Validator(schema, format_checker=FormatChecker()).validate
example = load("examples/synthetic-acme/ledger.json")
validate(example)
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
cases = load("evals/cases.json")
assert len(cases) == len({case["id"] for case in cases}) == 6
verdicts = schema["properties"]["assessments"]["items"]["properties"]["verdict"]["enum"]
assert all(case["expected"] in verdicts and case["scenario"] and case["check"] for case in cases)
print("PASS: ledger schema, hash, evidence references, and six eval fixtures.")
