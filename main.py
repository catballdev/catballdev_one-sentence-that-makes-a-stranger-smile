"""Competition entry emitter for make.fun.

Reads line.txt beside this script and writes entry.txt deterministically.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to /output."""
    # Fall back to /output when MAKEFUN_OUTPUT_DIR is unset or empty.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy line.txt verbatim to entry.txt inside the target output directory."""
    # Resolve relative to this script so execution from another cwd still finds line.txt.
    source_path = Path(__file__).resolve().parent / "line.txt"
    entry_bytes = source_path.read_bytes()

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "entry.txt"
    output_path.write_bytes(entry_bytes)
    # Explicitly set 0644 so files remain world-readable regardless of process umask.
    output_path.chmod(0o644)


if __name__ == "__main__":
    main()
