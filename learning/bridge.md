# From the background to the result

[Milestones](README.md) · [Scientific account](../science/README.md)

## Starting point

John Watrous, [The Theory of Quantum Information](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf). The 2018 text, Section 6.3.1, explains teleportation and dense coding. Follow the Bell-state contraction first and then replace correction by port selection.

In ordinary teleportation a classical message determines a correction. Here its literal interpretation selects a physical qubit. A one-bit error changes that physical choice. Bob cannot collect the contents of two likely ports.

Consider two ports and a single address bit. If Alice sees one sign matching the input and one opposite sign, she sends the matching label. The chance of receiving the matching qubit is 1−p. If both signs agree with each other the choice has no effect. Averaging the cases gives fidelity 3/8−p/4 for this basis strategy. At p = 1/2 it returns exactly 1/4.

With many bits, matching just one port has negligible value. The [strategy](../science/address.md) instead looks for a whole neighborhood with a small excess of matches. Its weights are fixed by the physical channel.
