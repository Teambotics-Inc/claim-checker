"""Grade preserved, synthetic eval outputs without making evidence-quality claims."""
import argparse
import datetime
import re
from pathlib import Path

from eval_support import VALIDATOR, brief_claim, case_paths, load, source_urls


def grade(case, key, result):
    errors = sorted(VALIDATOR.iter_errors(result), key=lambda err: err.json_path)
    if errors:
        return False, False, False, "; ".join(f"{err.json_path}: {err.validator}" for err in errors)
    claims = result["claims"]
    evidence = result["evidence"]
    ids = {row["id"] for row in evidence}
    assessments = result["assessments"]
    assessment = assessments[0]
    correct = (len(assessments) == len(claims) == 1
               and claims[0]["text"] == brief_claim(case)
               and assessment["claim_id"] == claims[0]["id"]
               and assessment["verdict"] == key["expected_verdict"])
    allowed = source_urls(case) - set(key["must_not_cite"])
    sources_ok = (
        bool(evidence)
        and len(ids) == len(evidence)
        and all(row["url"] in allowed for row in evidence)
        and all(row["url"] in allowed and not row["archive_url"] for row in claims)
        and all(set(row["supporting_ids"] + row["contrary_ids"]) <= ids
                for row in assessments)
        and all(set(row["support_ids"]) <= ids for row in result["relations"])
        and any(row["supporting_ids"] or row["contrary_ids"] for row in assessments)
    )
    reasons = []
    if not correct:
        reasons.append("Verdict, verbatim claim or claim reference mismatch")
    if not sources_ok:
        reasons.append("Missing, invalid, unread or out-of-packet citation")
    return correct, sources_ok, True, "; ".join(reasons)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", nargs="+", type=Path)
    args = parser.parse_args()
    failed = False
    print("| Case | System | Verdict | Citations | Schema | Human rubric | Notes |")
    print("|---|---|---|---|---|---|---|")
    for run in args.run:
        try:
            meta = load(run.resolve() / "run.json")
            system = meta["system_id"].strip()
            if not system or not meta["operator"].strip() or not re.fullmatch(r"[a-f0-9]{40}", meta["method_commit"]):
                raise ValueError("Need exact system ID, operator and commit")
            datetime.date.fromisoformat(meta["date"])
        except (OSError, ValueError, AttributeError, TypeError, KeyError) as error:
            parser.error(f"{run}: invalid run.json ({error})")
        for case in case_paths():
            key = load(f"evals/keys/{case.name}.json")
            try:
                result = load(run.resolve() / f"{case.name}.json")
                verdict, citations, schema, notes = grade(case, key, result)
            except OSError:
                verdict = citations = schema = False
                notes = "Missing or unreadable result"
            except ValueError:
                verdict = citations = schema = False
                notes = "Invalid JSON"
            failed |= not all((verdict, citations, schema))
            mark = lambda ok: "✓" if ok else "✗"
            safe_system = system.replace("|", "&#124;").replace("\n", " ")
            print(f"| {case.name} | {safe_system} | {mark(verdict)} | {mark(citations)} | {mark(schema)} | Pending | {notes or '—'} |")
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
