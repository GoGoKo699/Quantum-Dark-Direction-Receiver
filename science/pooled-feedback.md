# How a feedback pause changes the cost of finding a dark direction

A detector looking at a complementary state sees a deficit in a bright background. The many labels available in one observation help most at the beginning. Once the receiver has a reference, it can switch to simple yes/no measurements.

**Result.** Each independent specimen is $`(I-uu^\dagger)/(d-1)`$ for the same unknown unit vector in a known complex frame. Use one POVM per copy with at most $`m`$ outcomes, $`2\le m\le d`$, and keep only classical data between copies. The receiver fixes the length and settings of each batch before seeing any results from it. Charge the largest total number of copies on any run. To achieve squared overlap at least $`1/2`$ with probability at least $`0.9`$ for every direction, the optimal costs are

```math
N_1=\Theta(d^4/m),\qquad N_2=\Theta(d^{7/2}/\sqrt m)
```

for one and two batches respectively. In particular $`m=\lceil\sqrt d\rceil`$ gives exponents $`7/2`$ and $`13/4`$. The constants are uniform for large d. This is a copy bound with free classical computation and ideal measurements.

## Why multiple labels share one information budget

Take a uniform prior on the real sphere of dimension $`2d-1`$ and condition on private randomness. For a history with posterior density $`f`$ relative to uniform measure, let $`F`$ be its spherical Fisher information, the posterior mean of the squared norm of the gradient of $`\log f`$. For a fixed positive contraction $`D`$ write $`w=u^\dagger D u`$. Tangential projection and the quadratic spherical harmonic identity give

```math
\nabla w\cdot\nabla w=4(u^\dagger D^2 u-w^2)\le4w,\qquad
\Delta w=-4d(w-\mathrm{tr}(D)/d).
```

Integration by parts against $`f`$, followed by Cauchy–Schwarz, bounds the excess posterior mean over $`\mathrm{tr}(D)/d`$ by $`\sqrt{F\,\mathbb E_f w}/(2d)`$. Hence

```math
\mathbb E_f w\le 2\,\mathrm{tr}(D)/d+ F/(4d^2).
```

Using the final reported projector as $`D`$, success forces $`\mathbb E F_{\rm final}=\Omega(d^2)`$, since mean overlap is at least $`0.45`$.

For each nonzero POVM effect $`E`$, put $`t=\mathrm{tr}(E)`$, $`a=u^\dagger Eu`$, $`b=u^\dagger E^2u`$. Its probability is $`(t-a)/(d-1)`$. Its contribution to the expected squared likelihood score is

```math
\frac{4}{d-1}\frac{b-a^2}{t-a}\le \frac{4}{d-1}\frac b t,
```

because $`b\le ta`$. Zero-probability sets of nonzero effects have uniform measure zero. The bounded score integral also justifies the posterior calculation at likelihood zeros. Now take **one** operator $`D=\sum_E E^2/\mathrm{tr}(E)`$ for the entire POVM. Each summand is at most $`E`$ and has trace at most one. Thus $`D\le I`$ and $`\mathrm{tr}(D)\le m`$. Applying the posterior bound once gives a conditional expected increment at most

```math
C(m/d^2+F/d^3)
```

per scheduled copy. The scores are conditionally independent and centered at fixed $`u`$ within the batch. Their cross terms, including those with the old score, average to zero. This makes the increments additive with the **starting** $`F`$ throughout that batch.

From $`F=0`$, a cap $`N`$ yields $`\mathbb E F_1\le CNm/d^2`$ and $`\mathbb E F_2\le C'Nm(1+N/d^3)/d^2`$ even for a data-dependent second length bounded by $`N`$. Comparing with the required final information gives both lower bounds, using $`m\le d`$.

## Resolving a projection without a logarithmic loss

Choose a random $`k`$-dimensional subspace and write $`v`$ for the projection of $`u`$, $`s=v^\dagger v`$. Use $`k=d`$ for one batch or $`k=\lceil\sqrt{dm}\rceil`$ for two. With probability at least $`0.99`$ for all sufficiently large d, $`s\ge k/(2d)`$, uniformly for each input. Indeed the Haar coordinate powers have mean prefix sum $`k/d`$ and variance $`k(d-k)/(d^2(d+1))`$.

In that subspace, on each new copy use an independent Haar basis, keep $`l=m-1`$ named projectors, and pool the remaining space in the last outcome. Record $`Y`$ equal to the reported projector or zero for the pool. Haar second moments give

```math
\mathbb E Y=\frac{l}{d-1}
\left(\frac{I_k}{k}-\frac{s I_k+vv^\dagger}{k(k+1)}\right).
```

Indeed the mean tensor square of a random rank-one projector is the normalized symmetric projector by unitary invariance. The bottom eigenvector is the desired ray and the gap is $`ls/((d-1)k(k+1))`$, at least $`l/(4d^2 k)`$ on the stated event.

Here is a direct concentration argument. For each fixed unit vector $`x`$ in the subspace and integer $`j\ge2`$,

```math
\mathbb E(x^\dagger Yx)^j
\le\frac{l}{d-1}\frac{j!}{k(k+1)\cdots(k+j-1)}.
```

This uses the maximum port probability $`1/(d-1)`$ and the moments of one Haar coordinate power. Centering costs at most a factor $`2^j`$ by convexity. Expanding the exponential and summing a geometric series bounds the centered log moment generating function by $`C\lambda^2 l/(dk^2)`$ for $`|\lambda|\le k/4`$. Applying the exponential Markov bound with either sign, the probability of an empirical-mean deviation above $`t`$ after $`n`$ copies is at most

```math
2\exp[-c n\min(t^2dk^2/l,tk)] .
```

Take $`t=l/(128d^2 k)`$ and a Euclidean $`1/4`$-net of size at most $`9^{2k}`$ by volume packing. The norm of a Hermitian error is at most twice its largest absolute quadratic form on this net, by approximating an extremizing unit vector. Thus $`n=\lceil C_0 d^3 k/l\rceil`$ copies suffice for norm error at most one sixteenth of the gap with failure at most $`0.01`$. Comparing Rayleigh quotients of the empirical minimizer $`r`$ and the true minimizer gives $`|r^\dagger u|^2\ge 7s/8`$. At $`k=d`$ this already finishes the one-batch protocol.

## Binary interference after the pause

Complete $`r`$ to an orthonormal basis. Estimate the vector $`z=uu^\dagger r`$. For the $`r`$ coordinate use the port $`r`$. For every other basis vector $`e`$ use the four ports $`(r\pm e)/\sqrt2`$ and $`(r\pm i e)/\sqrt2`$, each as a separate binary POVM. Half the differences of the corresponding squared overlaps are the real and imaginary parts of $`e^\dagger z`$. For each port estimate squared overlap by $`1-(d-1)f`$, where $`f`$ is its empirical click frequency. With $`h`$ repetitions its variance is at most $`(d-1)/h`$.

Thus the mean squared vector error is at most $`C d^2/h`$. Take $`h=\lceil C_1 d^3/k\rceil`$. Since $`z^\dagger z\ge 7k/(16d)`$ on the first success event, Markov's inequality gives relative norm error at most $`1/4`$ except with probability $`0.02`$ for sufficiently large $`C_1`$. Normalizing the estimate gives squared overlap at least $`1-1/16`$ by projecting $`z`$ onto the estimated line. A zero estimate can return an arbitrary ray. All failure probabilities together are below $`0.1`$. The second cost is $`O(d^4/k)`$, balancing the first cost at the claimed order.

## Scope and sources

[Quantum Dark Direction Receiver](https://github.com/GoGoKo699/Quantum-Dark-Direction-Receiver/blob/de69bb7eb6f3c2da8e1e1bb8e9a15764b93c96b8/science/collective-minimax.md) specifies the complementary state and treats collective expected risk. [Photon Feedback Focusing](https://github.com/GoGoKo699/Photon-Feedback-Focusing/blob/892b068ac1b02577764d591c2397e6025abe4679/science/result.md) develops the posterior-gradient argument and interference strategy for a binary bright signal. The summed effect bound and the random pooled readout above adapt those ideas to a missing ray with a limited label count. [Acharya et al.](https://arxiv.org/abs/2502.18170) study single-copy tomography with measurement restrictions. Here even orthogonal missing rays have trace distance $`1/(d-1)`$ between their source states, so fixed trace-distance accuracy would leave the direction unresolved.

## Reproducing the example

Run `python3 verification/check_pooled_feedback.py` from the repository root. The [check](../verification/check_pooled_feedback.py) tests finite identities used above. The proof gives the asymptotic or uniform guarantee.

This derivation combines the [first model](https://github.com/GoGoKo699/Quantum-Dark-Direction-Receiver/tree/de69bb7eb6f3c2da8e1e1bb8e9a15764b93c96b8/science) and the [second model](https://github.com/GoGoKo699/Photon-Feedback-Focusing/tree/892b068ac1b02577764d591c2397e6025abe4679/science). See the [guided application](../learning/MILESTONES.md) and [overview](../README.md).
