# Erdős minimum overlap constant: best known upper bound

**QUANTÆGIS, December 2026**

**C_1b ≤ 0.380854896856520233**

Exact value of the bound:

    98531018124013948604279905/258710125397530643387121664 = 0.380854896856520232518041405650...

At release this was the lowest upper bound known for the constant.

## The function

`construction.json` describes a step function f on [-1, 1] with N = 6,848 equal cells. On cell i its height is H[i]/D, with D = 2^40. Its integral is exactly 1. The largest overlap of f with its complement 1 - f, over all shifts, is exactly the fraction above, and it is reached at a single shift.

## Check it yourself

    python3 verify.py construction.json

`verify.py` uses only the Python standard library, with integers and exact fractions throughout. It checks the format, the bounds 0 <= H[i] <= D and the mass, then computes the overlap exactly at all 13,695 grid shifts. It takes a few seconds. `VERIFY_OUTPUT.txt` is its output.

## Where it comes from

The function was obtained by refining, on the same grid, the 6,848-cell witness published by Corollary Labs (corollarylabs/erdos-minimum-overlap-c5 v1.1.0, MIT licence), whose exact bound is 0.38085489942873515833... This release improves on it by 2.5722e-9.

## Timestamp

`TIMESTAMP/` holds the heights as plain text and an OpenTimestamps proof that the file existed on 9 December 2026 UTC (Bitcoin block 979,374).

## Credit and licence

QUANTÆGIS. Prepared with AI assistance (Claude, Anthropic); exact verification reviewed by the submitter.

MIT licence, see `LICENSE`.
