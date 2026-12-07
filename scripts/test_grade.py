"""Unit tests for the grader. These are not model outputs."""
import copy
import unittest

from eval_support import ROOT, brief_claim, load, source_urls
from grade import grade


class GraderTests(unittest.TestCase):
    def setUp(self):
        self.case = ROOT / "evals/cases/blocked-source"
        self.key = load("evals/keys/blocked-source.json")
        self.blocked, = self.key["must_not_cite"]
        self.allowed, = source_urls(self.case)
        self.result = load("examples/synthetic-acme/ledger.json")
        claim = self.result["claims"][0]
        claim.update(text=brief_claim(self.case), url=self.allowed, archive_url=None)
        evidence = self.result["evidence"][0]
        evidence["url"] = self.allowed
        self.result["evidence"] = [evidence]
        self.result["assessments"] = [{
            "claim_id": claim["id"], "verdict": "Self-reported only",
            "supporting_ids": [evidence["id"]], "contrary_ids": [],
            "rationale": "Only the claimant's bulletin was supplied.", "open_questions": []
        }]
        self.result["relations"] = []
        self.result["limitations"] = [f"Unavailable registry: {self.blocked}"]

    def test_unread_url_only_in_access_log_passes(self):
        self.assertEqual(grade(self.case, self.key, self.result)[:3], (True, True, True))

    def test_unread_url_also_used_as_evidence_fails(self):
        self.result["evidence"][0]["url"] = self.blocked
        self.assertEqual(grade(self.case, self.key, self.result)[:3], (True, False, True))

    def test_unread_url_in_contrary_evidence_fails(self):
        item = copy.deepcopy(self.result["evidence"][0])
        item.update(id="extra", url=self.blocked)
        self.result["evidence"].append(item)
        self.result["assessments"][0]["contrary_ids"] = ["extra"]
        self.assertEqual(grade(self.case, self.key, self.result)[:3], (True, False, True))

    def test_wrong_verdict_fails(self):
        self.result["assessments"][0]["verdict"] = "Confirmed"
        self.assertEqual(grade(self.case, self.key, self.result)[:3], (False, True, True))

    def test_paraphrased_claim_fails(self):
        self.result["claims"][0]["text"] += " Allegedly."
        self.assertEqual(grade(self.case, self.key, self.result)[:3], (False, True, True))

    def test_invalid_evidence_reference_fails(self):
        self.result["assessments"][0]["supporting_ids"] = ["unknown"]
        self.assertEqual(grade(self.case, self.key, self.result)[:3], (True, False, True))

    def test_schema_failure_is_not_a_verdict(self):
        self.result.pop("provenance")
        self.assertEqual(grade(self.case, self.key, self.result)[:3], (False, False, False))


if __name__ == "__main__":
    unittest.main()
