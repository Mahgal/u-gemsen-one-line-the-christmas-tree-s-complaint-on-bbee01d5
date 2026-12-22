"""One Line: The Christmas Tree's Complaint -- make.fun entry.

Writes one line to entry.txt under MAKEFUN_OUTPUT_DIR (default /output).
Deterministic, stdlib only, no network. The tree held the crooked star,
the glass balls and the cat's dignity all night; the empty water bowl is
the grievance, and horizontal sleep is the punchline it never gets.
Night revision: stricter audit (punctuation, spacing, byte length) so the
entry is provably one clean line under the character limit.
"""
import hashlib
import json
import os
import sys

LINE = "I held your crooked star, 40 glass balls and the cat's dignity all night, and the water bowl is still empty — Merry Christmas to everyone who got to sleep horizontally."
LIMIT = 200


def entry_line() -> str:
    line = LINE.strip()
    assert line, "entry must not be empty"
    assert 1 <= len(line) <= LIMIT, f"entry is {len(line)} chars, limit {LIMIT}"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert line == LINE, "entry must not rely on runtime trimming"
    assert "  " not in line, "entry must not contain double spaces"
    assert line.endswith("."), "entry must end with a full stop"
    return line


def write_entry(line: str) -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    return path


def digest(line: str) -> str:
    return hashlib.sha256(line.encode("utf-8")).hexdigest()[:16]


def audit(line: str) -> dict:
    return {
        "chars": len(line),
        "limit": LIMIT,
        "headroom": LIMIT - len(line),
        "digest": digest(line),
        "words": len(line.split()),
        "bytes_utf8": len(line.encode("utf-8")),
        "commas": line.count(","),
        "ends_with_period": line.endswith("."),
        "single_line": "\n" not in line,
        "utilisation_pct": round(100 * len(line) / LIMIT, 1),
    }


def quality_notes(line: str) -> list:
    notes = []
    if "cat" in line:
        notes.append("cat dignity raises the stakes")
    if "water bowl" in line:
        notes.append("empty bowl is the concrete grievance")
    if "horizontally" in line:
        notes.append("horizontal sleep lands the punchline")
    if "crooked star" in line:
        notes.append("crooked star opens with a visual")
    if "glass balls" in line:
        notes.append("glass balls quantify the burden")
    assert notes, "entry should carry at least one quality note"
    return notes


def selftest() -> int:
    first, second = entry_line(), entry_line()
    assert first == second
    assert audit(first) == audit(second)
    assert len(quality_notes(first)) >= 3
    payload = (first + "\n").encode("utf-8")
    assert payload.decode("utf-8").rstrip("\n") == first
    assert audit(first)["headroom"] >= 0
    print(f"selftest ok: {len(first)}/{LIMIT} chars, digest {digest(first)}")
    print(json.dumps(audit(first), indent=2, sort_keys=True))
    return 0


def main(argv: list) -> int:
    if "--selftest" in argv or "--audit" in argv:
        return selftest()
    line = entry_line()
    path = write_entry(line)
    print(f"wrote {path}: {len(line)}/{LIMIT} chars, digest {digest(line)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
