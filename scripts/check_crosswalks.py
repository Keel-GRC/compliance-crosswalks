"""Verify a local Keel crosswalk release using only Python 3.10+ standard libraries.

Run python3 scripts/check_crosswalks.py [directory] from the repository root.
This checks consistency, not the correctness of a compliance interpretation.
"""
import argparse
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

HEADER = ["control_key", "control_name", "framework_key", "framework_name", "clause_ref"]
ATTRIBUTION = "NorthStar Systems and Operations, LLC (https://keelgrc.com)"


def unique_fields(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Repeated JSON field {key!r}")
        result[key] = value
    return result


def field(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Expected nonempty text, received {value!r}")
    # Only normalize surrounding whitespace. Never parse references as numbers.
    return value.strip()


def index_names(records, kind):
    names = {}
    for row in records:
        key = field(row["key"])
        if key in names:
            raise ValueError(f"Duplicate {kind} key {key!r}")
        names[key] = field(row["name"])
    if not names:
        raise ValueError(f"No {kind} records")
    return names


def check(directory):
    doc = json.loads((directory / "crosswalks.json").read_text(encoding="utf-8"),
                     object_pairs_hook=unique_fields)
    meta = doc["meta"]
    version = meta.pop("version")
    # Generator hashes two-space UTF-8 JSON with original key order and a final LF.
    # This release schema has only strings and integer counts as scalar values.
    serialized = json.dumps(doc, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
    if version != "sha256-" + hashlib.sha256(serialized.encode()).hexdigest():
        raise ValueError("Version digest mismatch")
    if (meta["license"], meta["attribution"], meta["source"]) != (
        "CC-BY-4.0", ATTRIBUTION, "https://keelgrc.com/open-source/"
    ):
        raise ValueError("Check license, attribution and source")
    frameworks = index_names(meta["frameworks"], "framework")
    controls = index_names(doc["controls"], "control")
    if type(meta["controlCount"]) is not int or meta["controlCount"] != len(controls):
        raise ValueError("Control count mismatch")

    expected = Counter()
    for control in doc["controls"]:
        key = field(control["key"])
        for framework, refs in control["crosswalks"].items():
            framework = field(framework)
            if framework not in frameworks:
                raise ValueError(f"Unknown JSON framework {framework!r}")
            if not isinstance(refs, list):
                raise ValueError(f"Expected a reference list for {key}/{framework}")
            for ref in refs:
                expected[key, framework, field(ref)] += 1
    unused = frameworks.keys() - {item[1] for item in expected}
    if unused:
        raise ValueError(f"Unused frameworks: {sorted(unused)}")

    actual = Counter()
    with (directory / "crosswalks.csv").open(encoding="utf-8-sig", newline="") as data:
        rows = csv.reader(data, strict=True)
        if next(rows, None) != HEADER:
            raise ValueError("Unexpected CSV header")
        for row in rows:
            if len(row) != len(HEADER):
                raise ValueError(f"Wrong CSV field count at line {rows.line_num}")
            key, name, framework, label, ref = map(field, row)
            if key not in controls or framework not in frameworks:
                raise ValueError(f"Unknown CSV key at line {rows.line_num}")
            if controls[key] != name or frameworks[framework] != label:
                raise ValueError(f"CSV name mismatch at line {rows.line_num}")
            actual[key, framework, ref] += 1
    for source, counts in (("JSON", expected), ("CSV", actual)):
        for item, number in counts.items():
            if number > 1:
                raise ValueError(f"Duplicate {source} mapping {item!r} ({number} copies)")
    if actual != expected:
        missing = list((expected - actual).elements())
        extra = list((actual - expected).elements())
        raise ValueError(f"CSV missing {len(missing)}: {missing[:3]}. Extra {len(extra)}: {extra[:3]}")
    return len(controls), len(frameworks), actual.total(), version


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, nargs="?", default=Path.cwd())
    try:
        c, f, m, v = check(parser.parse_args().directory)
    except (OSError, ValueError, TypeError, KeyError, AttributeError, csv.Error) as error:
        parser.exit(1, f"Crosswalk verification failed: {error}\n")
    print(f"{c} controls, {f} frameworks, {m} matching mappings. {v}")
