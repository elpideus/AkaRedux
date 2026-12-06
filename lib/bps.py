"""Minimal BPS applier with CRC32 checks."""
import zlib

class BpsError(Exception):
    pass

def _num(p, pos):
    d = 0; s = 1
    while True:
        x = p[pos]; pos += 1
        d += (x & 0x7f) * s
        if x & 0x80:
            return d, pos
        s <<= 7; d += s

def source_crc(patch):
    return int.from_bytes(patch[-12:-8], "little")

def apply(src, p):
    if p[:4] != b"BPS1":
        raise BpsError("not a BPS patch")
    if zlib.crc32(p[:-4]) != int.from_bytes(p[-4:], "little"):
        raise BpsError("patch file is corrupt")
    if zlib.crc32(src) != source_crc(p):
        raise BpsError("source ROM is not the expected game")
    pos = 4
    ss, pos = _num(p, pos); ts, pos = _num(p, pos); ms, pos = _num(p, pos)
    pos += ms
    out = bytearray(); sr = tr = 0; end = len(p) - 12
    while pos < end:
        d, pos = _num(p, pos); a = d & 3; l = (d >> 2) + 1
        if a == 0:
            out += src[len(out):len(out) + l]
        elif a == 1:
            out += p[pos:pos + l]; pos += l
        else:
            o, pos = _num(p, pos); o = (-1 if o & 1 else 1) * (o >> 1)
            if a == 2:
                sr += o
                out += src[sr:sr + l]; sr += l
            else:
                tr += o
                for _ in range(l):
                    out.append(out[tr]); tr += 1
    if len(out) != ts or zlib.crc32(out) != int.from_bytes(p[-8:-4], "little"):
        raise BpsError("patched result failed its checksum")
    return bytes(out)
