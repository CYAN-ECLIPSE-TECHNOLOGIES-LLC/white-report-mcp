#!/usr/bin/env python3
"""ETO-56 regression: every version surface in this repo must agree.

The listing version of record is server.json "version". The README's
"Server name / version" line must match it exactly. (The hosted
server's serverInfo is asserted against the same value by the bench
delta's live probe; it is not readable from this repo.)

Run: python3 tests/check_version_surfaces.py  (exit 0 = pass)
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main():
    listed = json.loads((ROOT / "server.json").read_text())["version"]
    readme = (ROOT / "README.md").read_text()
    m = re.search(r"Server name / version:\*\* `white-report` v(\d+\.\d+\.\d+)", readme)
    assert m, "README carries no 'Server name / version' line"
    assert m.group(1) == listed, (
        f"README v{m.group(1)} != server.json {listed}")
    print(f"PASS all repo version surfaces agree at {listed}")


if __name__ == "__main__":
    main()
