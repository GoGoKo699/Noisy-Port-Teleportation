# Finite checks

[Scientific account](../science/README.md) · [Source](check.py)

Use Python 3.10 or newer and its standard library. From the repository root, run

> `python3 verification/check.py`

Expected output

> `Fourth moment 72 and two-port fidelity verified`

The check constructs overlapping Bell projectors explicitly and enumerates every sign pattern for the two-port basis strategy. The assertions cover the examples in the code. See the linked proofs for the general statements and limits.
