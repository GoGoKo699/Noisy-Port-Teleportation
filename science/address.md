# A sender using one basis

[Science guide](README.md) · [Checks](../verification/README.md)

## An explicit strategy

Measure the input and every Alice port in the computational basis. Encode outcomes by signs. Send the address i maximizing the weighted agreement with the input, using the transition probabilities wᵢⱼ as weights. Conditioned on the input sign, the port signs multiplied by that sign are independent fair signs ξⱼ. The output and reference are now basis states. A match passes the Bell test with probability 1/2 and a mismatch with zero. Therefore

> `4F−1 = s E maxᵢ Σⱼ aᵢⱼ ξⱼ,`

using the [normalized rows](score.md). The maximization can be done by evaluating N weighted sums. This is an entanglement-breaking protocol. Its asymptotic equality is for the vanishing excess above 1/4, well below the fidelity associated with useful entanglement transfer.

## Replacing signs without paying for every row

For z in real N-space define f(z) = ln(Σᵢ exp(b (az)ᵢ))/b with b = m. The difference from the maximum is at most ln N/b = ln 2. Let πᵢ(z) be the normalized exponential weights. The third derivative in coordinate j is b² times the third centered moment of aᵢⱼ under π, hence has magnitude at most 8b² Σᵢ πᵢ |aᵢⱼ|³.

Interpolate z = √u ξ + √(1−u) g for independent standard normals g and 0 < u < 1. Differentiating E f(z) and using Gaussian integration by parts gives

> `(1/2) Σⱼ [E ξⱼ ∂ⱼ f(z)/√u − E ∂ⱼ² f(z)].`

Conditioning on everything except ξⱼ, the first term in brackets is the average of the second derivative over the interval between the two allowed values of zⱼ, by the fundamental theorem of calculus. The second is the endpoint average. Their difference is bounded by 2√u times the largest third derivative on the interval. Along it each weight πᵢ varies by a factor at most exp(4bε), bounded uniformly for large m. Thus after taking expectations the sum in magnitude is at most

> `C b² E Σᵢ πᵢ(z) Σⱼ |aᵢⱼ|³ ≤ C b² ε.`

This use of the common weights avoids multiplying the worst entry by N. All derivatives are bounded for fixed m, so integration to the endpoints follows by continuity. The two expected maxima differ by O(1), negligible compared with √m.

## Enough separated Gaussian addresses

The normal row field has variance one and covariance ρ^d for rows at distance d, with ρ = 2p(1−p)/((1−p)²+p²) < 1 by multiplying the single-bit overlaps. Greedily select addresses of minimum distance L = ceil(√m), removing a ball of radius L−1 at each step. Each ball has at most (m+1)^L elements. The remaining code size K satisfies ln K = ln N − o(m).

Compare on this code with the Gaussian vector √(1−δ) gᵢ + √δ g₀, where δ = ρ^L and all displayed normals are independent before mixing. This vector has at least as large off-diagonal covariances and equal diagonal. Its expected maximum is no larger. To see the sign, interpolate between independent copies of the two fields with square-root coefficients. Gaussian integration by parts makes the derivative of the expected smooth maximum half the covariance difference contracted with its expected Hessian. The off-diagonal entries are −b πᵢ πⱼ and the diagonal difference vanishes. Let b increase for each finite field to recover the maximum.

The comparison maximum has expectation √(1−δ) times the expected maximum of K independent standard normals. This last expectation is asymptotic to √(2 ln K). The upper bound follows from the exponential moment. For any fixed fraction below one times that scale, the normal tail integrated over an interval of length reciprocal to the threshold gives K times the tail tending to infinity. Thus the maximum exceeds that fraction with probability tending to one. Its negative part is bounded in mean by the negative part of the first normal.

These bounds give the same leading coefficient as the quantum converse. They do not rule out a smaller order improvement by a collective sender measurement or solve the variant with a classical decoder at Bob’s end.
