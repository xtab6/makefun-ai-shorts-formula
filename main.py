"""Best AI Shorts Formula -- Lock Hook, Caption & Retention.

Deterministic program: prints one formula text (279 chars, gate 1-280)
to the output file the kit's gate names. No network, no clock, no random.
Stdlib only.
"""

import os

FORMULA = (
    "0-2s: 06:00 alarm; 'My AI farmed overnight, then broke.' "
    "Loop: what broke? "
    "CAPS word-by-word, Anton, yellow=$/time, low 3rd. "
    "BEATS 2-8 balance moved; 8-18 log 02:00/03:30/05:00; "
    "18-24 failure; 24-30 balance now; next Short: can it fix itself? "
    "Rehook 8,18. GPT/11Labs Adam/CapCut."
)

# Gate from the kit's competition.yaml: /output/entry.txt, UTF-8 text,
# 1 to 280 characters, not only white space.
MIN_CHARS = 1
MAX_CHARS = 280


def main():
    text = FORMULA
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise SystemExit(
            "gate fail: formula is %d chars, gate is %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise SystemExit("gate fail: formula is only white space")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Grader reads as uid 65534: the output must be world-readable.
    os.chmod(path, 0o644)
    # Read back and verify: what the grader will read is exactly the text.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        raise SystemExit("gate fail: read-back differs from formula")


if __name__ == "__main__":
    main()
