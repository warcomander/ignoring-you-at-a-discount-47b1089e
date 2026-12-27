import os
from pathlib import Path

ENTRY = "Out of office for New Year's Day: I have left my inbox with a cheaper me, who has already spent my gym budget and is ignoring you at a discount."

def main():
    """Write the one-sentence entry to the grader's entry file.

    The output directory comes from MAKEFUN_OUTPUT_DIR when the grader
    sets it, falling back to /output. Bytes are written explicitly as
    UTF-8 with no trailing newline so the entry is exactly ENTRY, one
    sentence inside the 1-280 character gate. The program is fully
    deterministic: no network, no clock and no randomness, so every
    grader run writes byte-identical output.
    """
    configured = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    out_dir = Path(configured or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))

if __name__ == "__main__":
    main()
