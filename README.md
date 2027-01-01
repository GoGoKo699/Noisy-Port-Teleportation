# Teleportation with a noisy port address

Can a collective quantum measurement at the sender compensate for a corrupted port selection at the receiver?

**For fixed independent bit errors on the address of a Bell port, the optimal entanglement fidelity tends to one quarter. A measurement in one basis attains the full leading excess over that baseline.**

| Regime | Result |
| --- | --- |
| Resource | N = 2^m independent qubit Bell pairs and one m-bit address |
| Noise | Each bit flips independently with fixed probability p between 0 and 1/2 |
| Optimal excess above 1/4 | Asymptotic to √(2 ln N) times ((1−p)²+p²)^(m/2) divided by four |

Bob releases the raw addressed port. He cannot decode the label, correct a state or combine ports. The theorem is about this fixed resource and receiver. It allows any joint sender measurement and counts every trial.

## Reading routes

- [Scientific account](science/README.md) · [From a noisy address to a matrix bound](science/score.md) · [A sender using one basis](science/address.md)
- [Thirty milestones](learning/README.md) · [Background and worked example](learning/bridge.md)
- [Related work](references/README.md) · [Structured bibliography](references/works.json)
- [Verification](verification/README.md) · [Reader guide](llms.txt)

## Reproduce the finite checks

Run `python3 verification/check.py` from the repository root. Python 3.10 or newer and its standard library are sufficient. The check constructs overlapping Bell projectors explicitly and enumerates every sign pattern for the two-port basis strategy.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
