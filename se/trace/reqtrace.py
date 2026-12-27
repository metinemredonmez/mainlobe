#!/usr/bin/env python3
"""Requirement-to-test traceability check.

Reads a YAML list of requirements, scans source files for `@req <ID>` and
`@test <ID>` tags, and reports gaps in both directions.

Exit codes: 0 no gaps, 1 gaps found, 2 invalid input.
Usage: python reqtrace.py --root . --req docs/requirements/req.yaml [--csv matrix.csv]
"""
import argparse
import csv
import os
import re
import sys

import yaml

ID = r"REQ-[A-Z]{2,4}-[0-9]{3}"
TAG = re.compile(r"@(req|test)\s+(" + ID + r")\b")
LEVELS = {"high", "low", "derived"}
METHODS = {"test", "analysis", "inspection", "demonstration"}
REQUIRED = ("id", "level", "text", "verification", "source")
OPTIONAL = ("owner", "rationale", "threshold")
EXTENSIONS = (".py", ".ts", ".tsx", ".js", ".mjs", ".c", ".h", ".cpp", ".rs", ".go")
SKIP_DIRS = {".git", "node_modules", "build", "dist", ".venv", "venv", "__pycache__", ".claude", ".next"}
HERE = os.path.dirname(os.path.abspath(__file__))


def validate(data):
    if not isinstance(data, list) or not data:
        return ["the file must contain a non-empty list of requirements"]
    errors, seen = [], set()
    for n, item in enumerate(data, 1):
        if not isinstance(item, dict):
            errors.append(f"item {n}: must be a mapping")
            continue
        name = str(item.get("id", f"item {n}"))
        for key in REQUIRED:
            if not isinstance(item.get(key), str) or not item[key].strip():
                errors.append(f"{name}: '{key}' is missing or not text")
        for key in item:
            if key not in REQUIRED + OPTIONAL:
                errors.append(f"{name}: unknown field '{key}'")
        if not re.fullmatch(ID, name):
            errors.append(f"{name}: id must look like REQ-ABC-001")
        if name in seen:
            errors.append(f"{name}: duplicate id")
        seen.add(name)
        if str(item.get("level")) not in LEVELS:
            errors.append(f"{name}: level must be one of {sorted(LEVELS)}")
        if str(item.get("verification")) not in METHODS:
            errors.append(f"{name}: verification must be one of {sorted(METHODS)}")
    return errors


def scan(root):
    found = {"req": {}, "test": {}}
    for folder, dirs, files in os.walk(root):
        # The tool's own folder is skipped so its tests are not counted.
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS
                         and os.path.abspath(os.path.join(folder, d)) != HERE)
        for name in sorted(files):
            if not name.endswith(EXTENSIONS):
                continue
            path = os.path.join(folder, name)
            with open(path, encoding="utf-8", errors="replace") as f:
                for line_no, line in enumerate(f, 1):
                    for kind, rid in TAG.findall(line):
                        found[kind].setdefault(rid, []).append(f"{os.path.relpath(path, root)}:{line_no}")
    return found


def find_gaps(reqs, found):
    gaps = [f"{r['id']}: verified by test, but no @test tag found"
            for r in reqs if r["verification"] == "test" and r["id"] not in found["test"]]
    known = {r["id"] for r in reqs}
    for kind in ("req", "test"):
        for rid, places in found[kind].items():
            if rid not in known:
                gaps.append(f"{rid}: @{kind} tag at {places[0]} points to an unknown requirement")
    return gaps


def main(argv=None):
    ap = argparse.ArgumentParser(description="Requirement-to-test traceability check")
    ap.add_argument("--root", default=".")
    ap.add_argument("--req", default="docs/requirements/req.yaml", help="path relative to --root")
    ap.add_argument("--csv")
    args = ap.parse_args(argv)

    try:
        with open(os.path.join(args.root, args.req), encoding="utf-8") as f:
            reqs = yaml.safe_load(f)
    except (OSError, yaml.YAMLError) as e:
        print(f"INVALID: {e}")
        return 2
    errors = validate(reqs)
    if errors:
        print("\n".join(f"INVALID: {e}" for e in errors))
        return 2

    found = scan(args.root)
    if args.csv:
        with open(args.csv, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["requirement", "level", "verification", "code", "tests"])
            for r in reqs:
                w.writerow([r["id"], r["level"], r["verification"],
                            ";".join(found["req"].get(r["id"], [])), ";".join(found["test"].get(r["id"], []))])

    gaps = find_gaps(reqs, found)
    # A tag shows that a test exists, not that it passes.
    manual = [r["id"] for r in reqs if r["verification"] != "test"]
    print(f"{len(reqs)} requirements, {len(gaps)} gaps, {len(manual)} need manual verification")
    for g in gaps:
        print(f"GAP: {g}")
    return 1 if gaps else 0


if __name__ == "__main__":
    sys.exit(main())
