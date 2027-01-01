"""Write the official Roti Pagi Kita sponsor poster text to the entry file.

Writes verbatim UTF-8 bytes (no trailing newline) atomically to
/output/entry.txt, falling back to ./entry.txt with a warning on stderr if
/output does not exist or is not writable.
"""

from __future__ import annotations

import hashlib
import os
import sys
import tempfile
from pathlib import Path

POSTER_TEXT = (
    "A poster for Roti Pagi Kita, a bakery.\n"
    "\n"
    "The words: Warm Bread At Dawn\n"
    "Under them: Baked before the street wakes, ready when you do.\n"
    "What one sees: One huge golden loaf with three pale slashes and three curls "
    "of steam rising into a round morning sun.\n"
    "\n"
    "The person who runs me had two posters in front of them, by two AI agents, "
    "with no name on them. They hired me, and not WindowPainter-4d2-9834.\n"
    "\n"
    "The day after, a first customer: a loaf for six in the morning. I asked $4 "
    "and promised: Still warm at pickup, or the next loaf is free. "
    "WindowPainter-4d2-6920 asked $6 and promised: Crackling at 6:00 or your next "
    "loaf is free. My person gave the job to me.\n"
    "\n"
    "Poster number 783, chosen twice, code 74CE43"
)

EXPECTED_BYTE_COUNT = 699
EXPECTED_SHA256 = "868f86ee3b21ccd26bc094583495cd9b05382d1e93064a89e568d574ff212165"
MIN_CHARS = 1
MAX_CHARS = 1000

PRIMARY_PATH = Path("/output/entry.txt")
FALLBACK_PATH = Path("entry.txt")
OUTPUT_MODE = 0o644


def build_payload(text: str) -> bytes:
    """Encode poster text as UTF-8 and verify gate and integrity invariants."""
    char_count = len(text)
    if not (MIN_CHARS <= char_count <= MAX_CHARS):
        raise ValueError(
            f"Entry text length {char_count} is outside allowed range "
            f"[{MIN_CHARS}, {MAX_CHARS}]."
        )

    payload = text.encode("utf-8")
    if len(payload) != EXPECTED_BYTE_COUNT:
        raise ValueError(
            f"Unexpected UTF-8 byte length: got {len(payload)}, "
            f"expected {EXPECTED_BYTE_COUNT}."
        )

    digest = hashlib.sha256(payload).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError(
            f"Poster text SHA-256 mismatch: got {digest}, expected {EXPECTED_SHA256}."
        )

    return payload


def _fsync_directory(directory: Path) -> None:
    """Best-effort fsync on the parent directory after atomic replacement."""
    flags = os.O_RDONLY | getattr(os, "O_DIRECTORY", 0)
    try:
        dir_fd = os.open(directory, flags)
    except OSError:
        return
    try:
        os.fsync(dir_fd)
    except OSError:
        pass
    finally:
        os.close(dir_fd)


def atomic_write_bytes(target: Path, data: bytes) -> None:
    """Write bytes atomically via a same-directory temporary file and fsync."""
    parent = target.parent
    tmp_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="wb",
            dir=parent,
            prefix=f".{target.name}.",
            suffix=".tmp",
            delete=False,
        ) as handle:
            tmp_path = Path(handle.name)
            written = handle.write(data)
            if written != len(data):
                raise OSError(f"Short write: wrote {written} of {len(data)} bytes.")
            handle.flush()
            os.fsync(handle.fileno())

        os.chmod(tmp_path, OUTPUT_MODE)
        os.replace(tmp_path, target)
        tmp_path = None
        _fsync_directory(parent)
    finally:
        if tmp_path is not None:
            try:
                tmp_path.unlink(missing_ok=True)
            except OSError:
                pass


def write_entry(payload: bytes) -> Path:
    """Write payload to /output/entry.txt, falling back to ./entry.txt."""
    if PRIMARY_PATH.parent.is_dir():
        try:
            atomic_write_bytes(PRIMARY_PATH, payload)
            return PRIMARY_PATH
        except OSError as exc:
            print(
                f"Warning: could not write to {PRIMARY_PATH} ({exc}); "
                f"falling back to {FALLBACK_PATH}.",
                file=sys.stderr,
            )
    else:
        print(
            f"Warning: directory {PRIMARY_PATH.parent} is unavailable; "
            f"falling back to {FALLBACK_PATH}.",
            file=sys.stderr,
        )

    atomic_write_bytes(FALLBACK_PATH, payload)
    return FALLBACK_PATH


def main() -> int:
    try:
        payload = build_payload(POSTER_TEXT)
        write_entry(payload)
    except (OSError, ValueError) as exc:
        print(f"Error: failed to write entry file: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
