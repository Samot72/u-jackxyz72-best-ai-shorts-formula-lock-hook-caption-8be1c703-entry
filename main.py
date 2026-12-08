"""Best AI Shorts Formula -- Lock Hook, Caption & Retention.

Writes the 277-character repeatable formula to $OUTPUT_DIR/entry.txt
(default /output/entry.txt). The formula packs the hook template, the
caption system, the second-by-second retention beat map, the tool chain
with exact settings, and the series carry-over, applied beat by beat to
the example Short "I Let My AI Farm a Testnet While I Slept".
"""

import os

FORMULA = (
    "HOOK 0-2s: 06:00 alarm CU, 'My AI farmed overnight. Watch this.' "
    "Loop:#-25s. CAPS: WbW Anton 90 lowctr, yellow=money/time. "
    "BEATS 0-3 alarm+bal, 4-9 02:00/03:30/05:00 1ln, 10-15 fail, "
    "16-20 re-hook, 21-30 reveal+Q. "
    "CHAIN: GPT+ElevenLabs .7+CapCut 9:16/30fps. SERIES: same locks."
)


def main():
    # Gate check: entry must be 1-280 UTF-8 characters, not only whitespace.
    assert 1 <= len(FORMULA) <= 280, f"formula length {len(FORMULA)} outside 1-280"
    assert FORMULA.strip(), "formula must not be only whitespace"
    out_dir = os.environ.get("OUTPUT_DIR", "/output/entry.txt")
    out_path = out_dir if out_dir.endswith("entry.txt") else os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(f"wrote {out_path} ({len(FORMULA)} chars, {len(FORMULA.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
