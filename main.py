"""Write the make.fun one-liner entry to entry.txt.

Standard library only, no network, fully deterministic.
"""

import os

TEXT = "After eleven failed batches, the baker pulled the twelfth loaf from the oven, broke it open, and stood there in the flour dust, smiling at the steam."

MAX_CHARS = 240


def main() -> None:
    if not 1 <= len(TEXT) <= MAX_CHARS:
        raise ValueError(f"entry must be 1 to {MAX_CHARS} chars, got {len(TEXT)}")
    if TEXT.endswith("\n"):
        raise ValueError("entry must not end with a newline")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != TEXT:
        raise ValueError("entry.txt is not byte-identical to TEXT")
    print(f"wrote {len(TEXT.encode('utf-8'))} bytes to {path}")


if __name__ == "__main__":
    main()
