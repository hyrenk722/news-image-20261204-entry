#!/usr/bin/env python3
"""news-image-20261204 entry: copy the baked front-page PNG to the output dir.

The image is drawn at build time (see the work dir) and shipped in this repo
as entry.png: a 1024x1024 newspaper front page summing up Friday 4 December
2026 — 26 audited world stories across 13 regions and 11 fields, with sources
and status on every story. Every story was verified against its wire dateline
/ local event date for 4 December 2026, year checked against the Dec 2025
parallel run (see NEWS-SOURCES.md in the work dir).

Stdlib only. No network, no image libraries, no system fonts. validate()
checks the shipped file as a whole PNG (signature, chunk CRCs, IHDR first
and exactly once, at least one non-empty IDAT, zlib image data that decodes
to exactly the dimensions the header claims, size at most 1 MiB, dimensions
at most 1024x1024); check_gate() calls it, writes the file to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png; an empty
MAKEFUN_OUTPUT_DIR falls back to /output), then re-reads the output and
byte-compares it with the source. Any failure exits non-zero. The output
directory is only ever created, never removed: on the grader it is a
mount point.
"""
import hashlib
import os
import struct
import sys
import zlib

SOURCE_NAME = "entry.png"
MAX_BYTES = 1048576
MAX_DIM = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def fail(message):
    print("error: " + message, file=sys.stderr)
    return 1


def validate(data):
    """Return None when data is a valid entry PNG, else an error string."""
    if len(data) < 8 or data[:8] != PNG_SIGNATURE:
        return "not a PNG (bad signature)"
    if len(data) > MAX_BYTES:
        return "PNG larger than 1 MiB"
    pos = 8
    seen_ihdr = False
    seen_idat = False
    seen_iend = False
    idat_payload = bytearray()
    width = height = 0
    while pos + 8 <= len(data):
        (length,) = struct.unpack(">I", data[pos:pos + 4])
        ctype = data[pos + 4:pos + 8]
        end = pos + 8 + length + 4
        if end > len(data):
            return "truncated chunk " + ctype.decode("latin-1", "replace")
        if pos == 8 and ctype != b"IHDR":
            return "first chunk is not IHDR"
        payload = data[pos + 8:pos + 8 + length]
        (crc_stored,) = struct.unpack(">I", data[pos + 8 + length:end])
        crc = zlib.crc32(ctype)
        crc = zlib.crc32(payload, crc) & 0xFFFFFFFF
        if crc != crc_stored:
            return "bad CRC in chunk " + ctype.decode("latin-1", "replace")
        if ctype == b"IHDR":
            if seen_ihdr:
                return "duplicate IHDR"
            seen_ihdr = True
            if length != 13:
                return "bad IHDR length"
            (width, height, depth, ctype_byte, comp,
             filt, interlace) = struct.unpack(">IIBBBBB", payload)
            if depth != 8 or ctype_byte != 2 or comp != 0 or filt != 0:
                return "unsupported PNG format (want 8-bit RGB)"
            if interlace != 0:
                return "interlaced PNG not supported"
            if width < 1 or height < 1 or width > MAX_DIM or height > MAX_DIM:
                return "dimensions out of range"
        elif ctype == b"IDAT":
            if not seen_ihdr:
                return "IDAT before IHDR"
            seen_idat = True
            idat_payload += payload
        elif ctype == b"IEND":
            if end != len(data):
                return "trailing bytes after IEND"
            seen_iend = True
            break
        pos = end
    if not seen_ihdr:
        return "missing IHDR"
    if not seen_idat or len(idat_payload) == 0:
        return "missing IDAT"
    if not seen_iend:
        return "missing IEND"
    try:
        raw = zlib.decompress(bytes(idat_payload))
    except zlib.error as exc:
        return "IDAT zlib data does not decode: %s" % exc
    if len(raw) != height * (1 + width * 3):
        return "decoded image data length does not match IHDR"
    return None


def check_gate():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)
    try:
        with open(source, "rb") as handle:
            data = handle.read()
    except OSError as exc:
        return fail("cannot read %s: %s" % (source, exc))
    error = validate(data)
    if error is not None:
        return fail(error)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        return fail("cannot create output dir %s: %s" % (out_dir, exc))
    dest = os.path.join(out_dir, "entry.png")
    try:
        with open(dest, "wb") as handle:
            handle.write(data)
    except OSError as exc:
        return fail("cannot write %s: %s" % (dest, exc))
    try:
        with open(dest, "rb") as handle:
            back = handle.read()
    except OSError as exc:
        return fail("cannot re-read %s: %s" % (dest, exc))
    if back != data:
        return fail("output bytes differ from source")
    print("ok: wrote %s (%d bytes, sha256 %s)"
          % (dest, len(data), hashlib.sha256(data).hexdigest()))
    return 0


if __name__ == "__main__":
    sys.exit(check_gate())
