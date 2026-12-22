"""One Line: The Christmas Tree's Complaint -- make.fun entry u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5.

Writes one line to entry.txt under MAKEFUN_OUTPUT_DIR
(default /output). Deterministic, stdlib only, no network.
Draft held the star and ornaments but ended on a generic tired-tree sigh.
Revision added the cat's dignity and the empty water bowl, closing on horizontal sleep so the tree's vertical grievance lands last.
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
    return {"chars": len(line), "limit": LIMIT,
            "headroom": LIMIT - len(line), "digest": digest(line),
            "words": len(line.split()), "is_ascii": line.isascii(),
            "ends_with_period": line.endswith(".")}


def selftest() -> int:
    first, second = entry_line(), entry_line()
    assert first == second
    assert audit(first) == audit(second)
    payload = (first + "\n").encode("utf-8")
    assert payload.decode("utf-8").rstrip("\n") == first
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
