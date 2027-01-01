# From a noisy address to a matrix bound

[Science guide](README.md) · [Next](address.md)

## Model and result

Alice receives one unknown qubit. Share N = 2^m copies of the normalized Bell state (00 + 11)/√2, with one labeled qubit of each pair at each end. The labels are binary m-tuples. Alice performs an arbitrary operation on her registers and sends one m-bit word i. The word is independently corrupted in each position with probability p in (0,1/2), fixed as m increases. Bob outputs the qubit with the received label j untouched. There is no decoding, erasure option or further communication. Any preparation of Alice's registers can be absorbed in her measurement. The shared state and Bob’s register layout are fixed.

Test the channel on half of a fresh Bell state, retaining the other half R. The objective F is the probability that R and the chosen output pass a Bell projection onto that same state. Let

> `wᵢⱼ = p^d (1−p)^(m−d), where d is the Hamming distance,`  
> `s = ((1−p)² + p²)^(m/2),       aᵢⱼ = wᵢⱼ/s.`

Every row of a has squared norm one and largest entry ε = ((1−p)/√((1−p)²+p²))^m, exponentially small. We prove

> `sup F = 1/4 + (1+o(1)) s √(2 ln N)/4.`

At p = 1/2 the address is independent of everything Alice does and the fidelity is exactly 1/4. At p = 0 this is the ordinary noiseless problem. Neither endpoint is covered by the estimate.

## Why these score operators apply

Write τ for trace divided by the matrix dimension. All pairs including the input Bell test together form a maximally entangled state between Alice and the remaining registers. A measurement effect on Alice gives its transpose, divided by the total dimension, as the unnormalized remote state, by expanding in the common basis. Call the transposed effects Mᵢ. They are positive and sum to identity. On R and port j write Pⱼ for the Bell projector tensored with identity elsewhere and Xⱼ = 4Pⱼ−I. Then

> `4F−1 = s Σᵢ τ(Mᵢ Hᵢ),        Hᵢ = Σⱼ aᵢⱼ Xⱼ.`

All Hᵢ act on the same reference qubit. Treating the Xⱼ as classical independent variables would change their moments. Instead for t > 0, Jensen's inequality in the spectral measures weighted by the effects gives

> `exp(t Σᵢ τ(Mᵢ Hᵢ)) ≤ Σᵢ τ(Mᵢ exp(t Hᵢ)) ≤ Σᵢ τ(exp(t Hᵢ)).`

No common eigenbasis is required. We bound one trace at a time.

## Gaussian comparison under the trace

Each Xⱼ is the sum of three terms σₐ on R times the transpose of σₐ at j, for the three Pauli matrices. Replace the three port matrices at each j by independent real standard normals, times identity on that port. Use fresh normals for each j. We claim that for t = √(2 ln N), the expected trace after all replacements differs from the original trace by a relative factor 1+o(1).

Here are the details for one replacement. Condition on all other terms in the exponent, with Hermitian sum A that acts trivially on port j. Let B be the term being exchanged, including the scalar t aᵢⱼ. The ordered exponential series for τ exp(A+B) has degree-k term given by integrating

> `τ(exp(u₀A) B exp(u₁A) B ... B exp(uₖA))`

over nonnegative u's summing to one, with simplex volume 1/k!. This follows by iterating the integral equation for exp(v(A+B)) from v = 0 to 1. Trace Hölder with exponents 1/u for the exponential factors and operator norm for B bounds the term in magnitude by τ(exp A) times ‖B‖^k/k!. The terms through degree two agree after expectation, since normalized port trace and Gaussian expectation both give zero means and covariance δₐᵦ, with the reference matrices kept in their original order.

For the two remainders the combined bound is C τ(exp A) |t aᵢⱼ|³. Indeed the unscaled norm is three for Xⱼ or the length of a standard three-dimensional normal vector after replacement, with finite exponential moment. Eventually tε ≤ 1. Each of the two expected traces is at least τ(exp A), by convexity of trace exponential and averaging over port conjugations or normal draws. Thus the relative factor is bounded in either direction by 1 + C |t aᵢⱼ|³ even after integrating the other draws. Multiplying costs at most exp(C t³ ε) = 1+o(1).

After replacement the sum acts on R as G·σ with G a standard three-dimensional normal, since each row has unit norm. Its eigenvalues are ±|G|. Radial integration gives E cosh(t|G|) = (1+t²) exp(t²/2), equivalently by differentiating the scalar normal moment generating function twice. Therefore the score is at most

> `[ln N + t²/2 + ln(1+t²) + o(1)]/t = (1+o(1)) √(2 ln N).`

The [attaining construction](address.md) needs only a classical maximum after local measurements.
