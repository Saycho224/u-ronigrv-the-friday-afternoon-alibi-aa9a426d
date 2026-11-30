"""Copy entry.txt to the make.fun output directory and verify its size.

Reads MAKEFUN_OUTPUT_DIR only as a path (default /output). Python 3.13
stdlib only. No subprocess, no dynamic import, no eval/exec.
"""

import hashlib
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")
    shutil.copyfile(SRC, dst)
    size = os.path.getsize(dst)
    if not 1 <= size <= 160:
        raise SystemExit(f"entry.txt size {size} out of gate (1-160 bytes)")
    src_hash = hashlib.sha256(open(SRC, "rb").read()).hexdigest()
    dst_hash = hashlib.sha256(open(dst, "rb").read()).hexdigest()
    if src_hash != dst_hash:
        raise SystemExit(f"sha256 mismatch: {src_hash} != {dst_hash}")
    print(f"wrote {dst} ({size} bytes, sha256 {dst_hash})")


if __name__ == "__main__":
    main()
