#!/usr/bin/env python3
"""Validate M0 evidence fixtures and cross-reference invariants.

Requires: python -m pip install 'jsonschema[format]>=4.18'
Run: python scripts/validate_evidence.py
This checks data contracts, NOT whether historical claims are true.
"""
import argparse
import copy
import csv
import io
import json
import re
from datetime import date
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
    if errors:
        return errors
    evidence = record.get("evidence", [])
    claims = record.get("claims", [])
    ids = [e.get("source_id") for e in evidence if isinstance(e, dict)]
    claim_ids = [c.get("claim_id") for c in claims if isinstance(c, dict)]
    if len(ids) != len(set(ids)):
        errors.append(f"{label}: duplicate source_id")
    if len(claim_ids) != len(set(claim_ids)):
        errors.append(f"{label}: duplicate claim_id")
    by_id = {e["source_id"]: e for e in evidence}
    for claim in claims:
        if not isinstance(claim, dict):
            continue
        for ref in claim.get("supports", []):
            if ref not in ids:
                errors.append(f"{label}: {claim.get('claim_id')} refers to missing source {ref}")
        if claim["status"] == "verified" and not any(
            ref in by_id and by_id[ref]["verification"] == "direct"
            and by_id[ref]["evidence_grade"] != "D"
            for ref in claim.get("supports", [])
        ):
            errors.append(f"{label}: verified claim needs direct, non-D support")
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


SITE_FIELDS = (
    "site_id display_name unit_type original_locator locator_kind earliest_supported_date "
    "latest_supported_date date_precision first_evidence_id second_evidence_id "
    "independent_family_count evidence_status archive_status reconstruction_status privacy_review notes"
).split()
SITE_KINDS = {"platform": {"platform"}, "host": {"host"}, "site": {"site"},
              "public-page": {"homepage", "page"}}
SITE_ENUMS = {
    "unit_type": SITE_KINDS,
    "locator_kind": {"observed-original", "reported-original", "pattern-only", "unknown"},
    "date_precision": {"day", "month", "year", "mixed", "unknown"},
    "evidence_status": {"verified", "partial", "candidate", "unverified"},
    "archive_status": {"direct-capture-verified", "locator-only", "secondary-only", "not-checked"},
    "reconstruction_status": {"none", "proposed", "experimental", "verified-differences"},
    "privacy_review": {"cleared-public-structure", "restricted", "pending"},
}


def observation_date(value):
    for length, precision, suffix in [(10, "day", ""), (7, "month", "-01"), (4, "year", "-01-01")]:
        if len(value) == length:
            date.fromisoformat(value + suffix)
            if not re.fullmatch(r"[0-9]{4}(?:-[0-9]{2}){0,2}", value):
                break
            return precision
    raise ValueError(value)


def check_sites(lines, records, label):
    """Check the index projection. Records must already pass check_record."""
    errors = []
    index = {}
    subjects = {}
    for record in records:
        sid = record["subject"]["id"]
        kind = record["subject"]["kind"]
        subjects.setdefault(sid, set()).add(kind)
        for item in record["evidence"]:
            eid = item["source_id"]
            if eid in index:
                errors.append(f"{label}: duplicate ledger source ID {eid}")
            index[eid] = (sid, item)
    rows = csv.DictReader(lines, strict=True)
    seen = set()
    try:
        if rows.fieldnames != SITE_FIELDS:
            return [f"{label}: unexpected site index header"]
        for row in rows:
            tag = f"{label}:{rows.line_num}"
            if None in row or None in row.values():
                errors.append(f"{tag}: invalid column count")
                continue
            sid = row["site_id"]
            if not re.fullmatch(r"[a-z0-9]+(?:[-_][a-z0-9]+)*", sid) or sid in seen:
                errors.append(f"{tag}: invalid or duplicate site_id")
            seen.add(sid)
            if not row["display_name"].strip():
                errors.append(f"{tag}: empty display_name")
            for key, allowed in SITE_ENUMS.items():
                if (key == "unit_type" or row[key]) and row[key] not in allowed:
                    errors.append(f"{tag}: invalid {key}")
            if not SITE_KINDS.get(row["unit_type"], set()) & subjects.get(sid, set()):
                errors.append(f"{tag}: no matching ledger subject and unit type")
            precisions = set()
            for key in ("earliest_supported_date", "latest_supported_date"):
                if row[key]:
                    try:
                        precisions.add(observation_date(row[key]))
                    except ValueError:
                        errors.append(f"{tag}: invalid ISO date in {key}")
            expected_precision = ("mixed" if len(precisions) > 1
                                  else next(iter(precisions), "unknown"))
            if row["date_precision"] not in {expected_precision, ""}:
                errors.append(f"{tag}: inconsistent date precision")
            if len(precisions) == 1 and all(row[key] for key in ("earliest_supported_date", "latest_supported_date")) and (
                row["earliest_supported_date"] > row["latest_supported_date"]
            ):
                errors.append(f"{tag}: observation range is reversed")
            refs = [row[key] for key in ("first_evidence_id", "second_evidence_id") if row[key]]
            cited = []
            if not row["first_evidence_id"]:
                errors.append(f"{tag}: missing first_evidence_id")
            for ref in refs:
                entry = index.get(ref)
                if entry is None or entry[0] != sid:
                    errors.append(f"{tag}: unresolved source {ref} for this subject")
                else:
                    cited.append(entry[1])
            families = {item["evidence_family"] for item in cited}
            if len(families) != len(cited):
                errors.append(f"{tag}: the second citation must be from a distinct family")
            known_families = {item["evidence_family"] for subject, item in index.values()
                              if subject == sid}
            count = row["independent_family_count"]
            if not re.fullmatch(r"[0-9]+", count) or count != str(len(known_families)):
                errors.append(f"{tag}: independent_family_count does not match ledger")
            if row["archive_status"] == "direct-capture-verified" and not any(
                item["verification"] == "direct" and item.get("capture_state") == "verified"
                and item["evidence_type"] == "archived-page" for item in cited
            ):
                errors.append(f"{tag}: direct-capture-verified lacks a directly verified capture")
    except csv.Error as exc:
        errors.append(f"{label}:{rows.line_num}: {exc}")
    return errors


def regression_tests(validator):
    def sample(stem):
        return json.loads((FIXTURES / f"{stem}.json").read_text(encoding="utf-8"))

    failures = []
    def require_error(errors, expected):
        if not any(expected in error for error in errors):
            failures.append(f"regression: expected {expected!r}, got {errors!r}")

    base = sample("candidate-capture")
    claim = copy.deepcopy(base)
    claim["claims"][0]["status"] = "verified"
    require_error(check_record(claim, validator, "synthetic"), "needs direct")
    bad_type = copy.deepcopy(base)
    bad_type["claims"][0]["supports"] = None
    require_error(check_record(bad_type, validator, "synthetic"), ".supports")
    no_review = copy.deepcopy(base)
    for review in ("privacy_review", "copyright_review"):
        del no_review[review]
        require_error(check_record(no_review, validator, "synthetic"), review)
    no_status = copy.deepcopy(base)
    no_status["privacy_review"] = {}
    require_error(check_record(no_status, validator, "synthetic"), "status")

    # Fixtures are only passed to the projection here. Never use them as
    # inputs for the real checked-in site index.
    row = dict(site_id="fixture-candidate", display_name="Synthetic test",
               unit_type="public-page", date_precision="unknown", first_evidence_id="E-LOC-001",
               independent_family_count="1", archive_status="locator-only",
               privacy_review="restricted")
    def index_test(values, records):
        buffer = io.StringIO()
        writer = csv.DictWriter(buffer, fieldnames=SITE_FIELDS)
        writer.writeheader()
        writer.writerow(values)
        buffer.seek(0)
        return check_sites(buffer, records, "synthetic index")

    projection = index_test(row, [base])
    if projection:
        failures.extend(projection)
    require_error(index_test(row, []), "unresolved source")
    require_error(index_test(dict(row, unit_type="host"), [base]), "unit type")
    require_error(index_test(dict(row, archive_status="direct-capture-verified"), [base]), "lacks a directly verified capture")
    require_error(index_test(dict(row, independent_family_count="2"), [base]), "count does not match")
    repeat = copy.deepcopy(base)
    repeat["evidence"].append(dict(repeat["evidence"][0], source_id="E-LOC-002"))
    require_error(index_test(dict(row, second_evidence_id="E-LOC-002"), [repeat]), "distinct family")
    require_error(index_test(dict(row, earliest_supported_date="2001-02-30"), [base]), "invalid ISO date")
    return failures


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sites", type=Path, default=ROOT / "datasets/sites.csv")
    parser.add_argument("--ledger", type=Path, action="append", default=[])
    args = parser.parse_args()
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
    errors.extend(regression_tests(validator))
    ledgers = []
    for path in args.ledger:
        try:
            record = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            errors.append(f"{path}: {exc}")
            continue
        ledger_errors = check_record(record, validator, str(path))
        errors.extend(ledger_errors)
        if not ledger_errors:
            ledgers.append(record)
    try:
        with args.sites.open(encoding="utf-8", newline="") as handle:
            errors.extend(check_sites(handle, ledgers, str(args.sites)))
    except (OSError, ValueError) as exc:
        errors.append(f"{args.sites}: {exc}")
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"PASS: {len(files)} evidence fixtures + evidence and CSV regressions; site index checked")
    return 0


if __name__ == "__main__":
    sys.exit(main())
