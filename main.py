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
    """Write via a temp file in the same directory, then rename into place."""
    out_dir = os.path.dirname(out_path) or "."
    os.makedirs(out_dir, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(payload)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_path, out_path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def main() -> int:
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    write_atomically(out_path, check_contract(LINE))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
