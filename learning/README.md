# Thirty milestones

[Overview](../README.md) · [Source and bridge](bridge.md) · [Scientific account](../science/README.md)

The first 9 questions build the model needed to understand the result. The remaining 21 follow its proof and implications, from the operator seen by each possible address to a matching achievable extreme value. Each step uses the preceding one unless a different dependency is listed.

## Background · [Source and worked example](bridge.md)

| ID | Uses | Question | Understanding target and connection |
| --- | --- | --- | --- |
| M01 | Start | What is a port? | One shared Bell pair supplies one candidate receiver qubit. |
| M02 | M01 | Why keep a reference? | Entanglement fidelity tests an input channel coherently. |
| M03 | M02 | Which state is the target? | The chosen qubit should reproduce a Bell pair with the reference. |
| M04 | M03 | What information may travel? | Alice sends exactly one binary address of length m. |
| M05 | M04 | What does Bob do? | The received word physically selects one untouched output. |
| M06 | M05 | How does noise mix ports? | A Hamming distance fixes the chance of each reported word. |
| M07 | M06 | What happens with no information? | An independent address gives Bell overlap one quarter. |
| M08 | M07 | How does a basis match score? | Equal basis signs give overlap one half while opposite signs give zero. |
| M09 | M08 | What changes at many ports? | A good address has many likely matches within its noise neighborhood. |

## Results · [From a noisy address to a matrix bound](../science/score.md)

| ID | Uses | Question | Understanding target and connection |
| --- | --- | --- | --- |
| M10 | M09 | Why transpose Alice’s effects? | A maximally entangled state identifies them with remote states. |
| M11 | M10 | What is the score operator? | A weighted sum of centered Bell projections records excess fidelity. |
| M12 | M11 | Why use a row norm? | It separates an exponentially small scale from the maximum. |
| M13 | M12 | Where is the quantum difficulty? | Port projectors overlap on the reference and need not commute. |
| M14 | M13 | How can effects be bounded separately? | Spectral Jensen bounds the aggregate by trace exponentials. |
| M15 | M14 | What survives port tracing? | Two Pauli insertions have exactly Gaussian covariance. |
| M16 | M15 | Why preserve matrix order? | The central spin factors cannot be commuted past other terms. |
| M17 | M16 | What makes replacement uniform? | Trace Hölder bounds higher terms relative to the remaining exponential. |
| M18 | M17 | Why are errors summable? | Each row has unit squared norm and tiny largest coefficient. |
| M19 | M18 | What law replaces a row? | A three-dimensional Gaussian field gives a radial moment. |
| M20 | M19 | How does the address count enter? | A logarithm of N balances the Gaussian moment cost. |

## Results · [A sender using one basis](../science/address.md)

| ID | Uses | Question | Understanding target and connection |
| --- | --- | --- | --- |
| M21 | M20 | Which measurements attain the bound? | A single basis turns the task into a fair-sign maximum. |
| M22 | M21 | Why smooth that maximum? | A bounded approximation admits controlled derivatives. |
| M23 | M22 | What cancels in interpolation? | First and second moments agree between signs and normals. |
| M24 | M23 | How is dimension avoided? | Exponential weights average row-wise cubic errors before summation. |
| M25 | M24 | What ties two rows together? | Their covariance is a power of the single-bit overlap. |
| M26 | M25 | Where are nearly independent labels found? | A greedy packing keeps exponentially many separated rows. |
| M27 | M26 | Why does larger covariance hurt? | The smooth maximum has negative mixed second derivatives. |
| M28 | M27 | What fixes the leading coefficient? | A normal maximum grows as the square root of twice the log count. |
| M29 | M28 | What conclusion follows about coherence? | A basis strategy matches leading excess despite destroying entanglement. |
| M30 | M29 | Which limits remain separate? | Decoding, modified resources and noise approaching either endpoint require new analyses. |
