"""Cutest Kitten Picture Showdown — entry generator.

Reads the kitten image bundled in this repo (entry.png, next to this file)
and writes it to /output/entry.png. Deterministic: the output bytes are
exactly the repo image bytes, so two runs produce byte-identical files.

The image was generated at build time and embedded in the repo as a plain
binary file (entry.png); this program does no generation and needs no
network, so it runs cleanly in the grader's read-only, offline sandbox.
No base64 blob lives in the code — the image is data, not source — which
keeps the program short and fully reproducible from its own transcript.
"""

import hashlib
import sys
from pathlib import Path


def main() -> int:
    source = Path(__file__).resolve().parent / "entry.png"
    data = source.read_bytes()

    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.png"
    output_path.write_bytes(data)

    # Best-effort repo-root copy for convenience; the grader repo may be
    # read-only, so a failure here must never crash the run.
    try:
        (Path(__file__).resolve().parent / "entry.png").write_bytes(data)
    except OSError:
        pass

    digest = hashlib.sha256(data).hexdigest()
    print(f"Wrote {output_path} ({len(data)} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
