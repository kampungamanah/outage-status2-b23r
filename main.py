import os
import sys
import tempfile

LINE = (
    "3 A.M. outage: writes are paused, reads and your data safe, "
    "we're fixing it now - next update 3:20; go back to sleep, we have the pager."
)

MIN_CHARS = 1
MAX_CHARS = 140


def check_contract(text: str) -> bytes:
    """Fail loudly before writing if the line breaks the entry contract."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be {MIN_CHARS}-{MAX_CHARS} characters")
    return text.encode("utf-8")


def write_atomically(out_path: str, payload: bytes) -> None:
    """Write via a temp file in the same directory, then rename into place.

    The grader reads outputs as a different user, so the finished file
    must be world-readable (0644). mkstemp creates its file 0600, and a
    rename keeps that mode, so chmod both the temp file (before the
    rename) and the target (after it) to 0644. The output directory is
    likewise kept traversable (0755), never left 0700.
    """
    out_dir = os.path.dirname(out_path) or "."
    os.makedirs(out_dir, exist_ok=True)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(payload)
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, out_path)
        os.chmod(out_path, 0o644)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def main() -> int:
    if len(sys.argv) > 1:
        out_path = sys.argv[1]
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
        out_path = os.path.join(out_dir, "entry.txt")
    write_atomically(out_path, check_contract(LINE))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
