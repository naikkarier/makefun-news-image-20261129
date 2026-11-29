"""Ship the 29 November 2026 world-news front page to the output dir.

The front page is drawn by render.py and kept beside this file as
entry.png. This program only checks it, a PNG of at most 1 MiB and
exactly 1024 by 1024 pixels with a complete chunk stream, and copies
it to /output/entry.png, so two runs write the same bytes. It makes no
network request and reads no clock.
"""
import hashlib
import os
import shutil
import struct

SIZE_LIMIT = 1048576
EXPECTED = (1024, 1024)


def png_dimensions(path):
    with open(path, "rb") as handle:
        head = handle.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG file")
    return struct.unpack(">II", head[16:24])


def png_complete(path):
    """Walk the PNG chunks and confirm IEND is the final one."""
    with open(path, "rb") as handle:
        blob = handle.read()
    if blob[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG file")
    pos = 8
    while pos + 12 <= len(blob):
        size = struct.unpack(">I", blob[pos:pos + 4])[0]
        kind = blob[pos + 4:pos + 8]
        pos += 12 + size
        if kind == b"IEND":
            if pos != len(blob):
                raise ValueError("entry.png has bytes after IEND")
            return
    raise ValueError("entry.png has no IEND chunk")


def digest(path):
    with open(path, "rb") as handle:
        return hashlib.sha256(handle.read()).hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if os.path.getsize(source) > SIZE_LIMIT:
        raise ValueError("entry.png is over the 1 MiB cap: %d bytes"
                         % os.path.getsize(source))
    got = png_dimensions(source)
    if got != EXPECTED:
        raise ValueError("entry.png is %dx%d, not 1024x1024" % got)
    png_complete(source)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, dest)
    if digest(source) != digest(dest):
        raise ValueError("copied entry.png differs from the source")
    print("copied", source, "->", dest, os.path.getsize(dest), "bytes",
          "sha256", digest(dest))


if __name__ == "__main__":
    main()
