# Hybrid Neuropixels recordings with imposed drift (IBL Brain Wide Map derivative)

Three 150 s, 64-channel raw AP-band recordings (30 kHz, int16, sample-major, 4,500,000 x 64), each with 12 planted units and imposed probe drift.
They are stored losslessly packed: time-differenced int16, compressed with zstd (`--long=27`).

Decode one file with zstd and the `unpack.py` script in this repository:

    zstd -dc --long=27 session_A.int16diff.zst | python3 unpack.py 64 > recording.int16.bin

| File | sha256 of the packed file | sha256 of the decoded recording |
|---|---|---|
| session_A.int16diff.zst | 169d9153ff6cd17ecacec35080495f76fcb23fb9c97a1863fa20107248126037 | 51025fbf46b08f9171b5bf8e19301ce141e47e5d5f262432a7e76af6f4299702 |
| session_B.int16diff.zst | 0ad2eedc6e7f56bde63564f3f36a8e04a3aae1ff94d51e7c37a39e40c1848d91 | 18e002cc22ee8b56e4236bef2540b471f429758b69882f15b4d3b3d3847de26d |
| session_C.int16diff.zst | 01f6482467cd54404907fda5f9721849646b69e9d8fb497ac866a30c8887eba1 | e080419f88a3050d12db60721166e5939370a4064ed2984e0902f69b7a23a3d8 |

## Source and licence

Derived from the International Brain Laboratory (IBL) Brain Wide Map raw recordings, DANDI:000409 version 0.260309.1324 (https://dandiarchive.org/dandiset/000409/0.260309.1324), licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).
These files are distributed under the same licence.

- session_A: sub-KS055, session b22f694e-4a34-4142-ab9d-2556c3487086, channels 312-375
- session_B: sub-ZFM-01936, session 4aa1d525-5c7d-4c50-a147-ec53a9014812, channels 296-359
- session_C: sub-PL030, session 2038e95d-64d4-4ecb-83d0-1308d3c598f8, channels 232-295
- Planted-unit waveforms: mean waveforms of IBL "good" units of sub-CSHL049, session c99d53e6-c317-4c53-99ba-070b26673ac4

Changes made to the original data: a 150 s slice from t = 1200 s of 64 contiguous channels; imposed probe drift (kriging interpolation, rounded back to int16); 12 planted units added per recording.
No filtering and no added noise.
