#!/usr/bin/env python3
"""Validate M0 evidence fixtures and cross-reference invariants.

Requires: python -m pip install 'jsonschema[format]>=4.18'
Run: python scripts/validate_evidence.py
This checks data contracts, NOT whether historical claims are true.
"""
import json
import sys
from pathlib import Path

try:
    from jsonschema import Draft202012Validator, FormatChecker
except ImportError:
    sys.exit("Missing dependency: pip install 'jsonschema[format]>=4.18'")

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = ROOT / "schemas/evidence.schema.json"
FIXTURES = ROOT / "fixtures/evidence"


def check_record(record, validator, label):
    errors = [f"{label}: {e.json_path}: {e.message}"
              for e in validator.iter_errors(record)]
    evidence = record.get("evidence", [])
    claims = record.get("claims", [])
    ids = [e.get("source_id") for e in evidence if isinstance(e, dict)]
    claim_ids = [c.get("claim_id") for c in claims if isinstance(c, dict)]
    if len(ids) != len(set(ids)):
        errors.append(f"{label}: duplicate source_id")
    if len(claim_ids) != len(set(claim_ids)):
        errors.append(f"{label}: duplicate claim_id")
    for claim in claims:
        if not isinstance(claim, dict):
            continue
        for ref in claim.get("supports", []):
            if ref not in ids:
                errors.append(f"{label}: {claim.get('claim_id')} refers to missing source {ref}")
    for ev in evidence:
        if not isinstance(ev, dict):
            continue
        # A candidate locator can be an A-type source *candidate*, but cannot
        # be treated as direct evidence of the captured page's contents.
        if ev.get("verification") == "locator-only" and ev.get("capture_state") == "verified":
            errors.append(f"{label}: locator-only evidence cannot be a verified capture")
        if ev.get("verification") == "direct" and ev.get("evidence_type") == "archived-page" and ev.get("capture_state") != "verified":
            errors.append(f"{label}: directly inspected archived-page requires verified capture_state")
    return errors


def main():
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    files = sorted(FIXTURES.glob("*.json"))
    if not files:
        sys.exit("No evidence fixtures found")
    errors = []
    for path in files:
        record = json.loads(path.read_text(encoding="utf-8"))
        errors.extend(check_record(record, validator, path.name))
    # Regression guards: reject dangling references, fake verified captures,
    # and reconstruction records missing mandatory disclosure.
    baseline = json.loads((FIXTURES / "candidate-capture.json").read_text(encoding="utf-8"))
    baseline["claims"][0]["supports"] = ["nonexistent-source"]
    if not check_record(baseline, validator, "negative-dangling"):
        errors.append("negative-dangling: validator failed to reject dangling source")
    baseline["claims"][0]["supports"] = ["E-LOC-001"]
    baseline["evidence"][0]["capture_state"] = "verified"
    if not check_record(baseline, validator, "negative-capture"):
        errors.append("negative-capture: validator failed to reject locator-only verified capture")
    rebuild = json.loads((FIXTURES / "reconstruction.json").read_text(encoding="utf-8"))
    del rebuild["reconstruction"]["assumptions"]
    if not check_record(rebuild, validator, "negative-reconstruction"):
        errors.append("negative-reconstruction: schema failed to reject missing disclosure")
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"PASS: {len(files)} evidence fixtures + 3 negative regression cases")
    return 0


if __name__ == "__main__":
    sys.exit(main())
