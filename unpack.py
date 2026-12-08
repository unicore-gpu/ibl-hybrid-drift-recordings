"""Decode a packed recording at image build: stdin = time-differenced int16 samples (zstd already removed),
stdout = the original sample-major int16 recording. Usage: zstd -dc X.int16diff.zst | python3 unpack.py N_CHANNELS > X.bin

Packing (tests/gen/pack.py) stores d[0] = x[0] and d[t] = x[t] - x[t-1] per channel, in int16 with wrap-around, so the
running sum in int16 restores x exactly. The Dockerfile checks the result against packed/SHA256SUMS.
"""
import sys
import numpy as np

n_ch = int(sys.argv[1])
rows = 1 << 16
src, dst = sys.stdin.buffer, sys.stdout.buffer
prev = np.zeros(n_ch, np.int16)
while True:
    buf = src.read(rows * n_ch * 2)
    if not buf:
        break
    if len(buf) % (n_ch * 2):
        sys.exit("unpack.py: input is not a whole number of samples")
    d = np.frombuffer(buf, np.int16).reshape(-1, n_ch)
    x = np.cumsum(d, axis=0, dtype=np.int16)
    x += prev                      # int16 arrays wrap, matching the packing
    prev = x[-1].copy()
    dst.write(x.tobytes())
