#!/usr/bin/env python3
"""Validates SVG/XML integrity, JSON color tokens, and zero-leak OpSec across brand-kit."""
import json
import pathlib
import re
import sys
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent.parent
HEX_RE = re.compile(r"^#[0-9A-Fa-f]{6}$")
PRIVATE_IP_RE = re.compile(r"\b(?:192\.168|10\.\d{1,3}|172\.(?:1[6-9]|2\d|3[01]))\.\d{1,3}\.\d{1,3}\b")

def main() -> int:
    for vec in list((ROOT / "icons").glob("*.svg")) + list((ROOT / "android").glob("*.xml")):
        ET.parse(vec)

    tokens = json.loads((ROOT / "tokens" / "onion-mesh-tokens.json").read_text(encoding="utf-8"))
    for k, entry in tokens["core_tokens"].items():
        assert HEX_RE.match(entry["hex"]), f"Invalid hex in {k}: {entry['hex']}"
    assert len(tokens["procedural_themes"]) == 6, "Expected 6 procedural themes"

    for p in ROOT.rglob("*"):
        if p.is_file() and ".git" not in p.parts and p.suffix in {".md", ".json", ".css", ".svg", ".xml", ".yml", ".py"}:
            txt = p.read_text(encoding="utf-8")
            if p.name != "validate_kit.py" and PRIVATE_IP_RE.search(txt):
                print(f"[FAIL] Private IP leak in {p}", file=sys.stderr)
                return 1

    print("[BRAND-KIT OK] All SVGs, Android VectorDrawables, JSON tokens, and OpSec checks passed.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
