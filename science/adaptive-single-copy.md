# The exact three-specimen adaptive single-copy optimum

Three separate projective measurements attain the optimal worst-case fidelity of any adaptive single-copy receiver on the [dark-ray source](model.md). The optimum is

~~~math
F_3^{\mathrm{one}}
= \frac{23}{60}
+ \frac{11\sqrt{3}+\sqrt{3947-528\sqrt{3}}}{960}.
~~~

The corresponding infidelity is approximately $`0.539457821629`$. The receiver uses exactly three independent specimens of $`\rho_f=(I-P_f)/2`$. Only classical records persist between specimens. An initially Haar-random laboratory setting makes the risk independent of $`f`$. The result assumes ideal control in a known laboratory frame and includes every outcome.

## Attaining receiver

1. Draw a laboratory basis by Haar conjugation and measure the first qutrit in that basis. Record its outcome ray $`a`$.
2. Measure the second qutrit in a basis mutually unbiased to the first. Record its outcome ray $`b`$. Choose the relative phase so that $`\langle a,b\rangle=t=1/\sqrt{3}`$. For any such pair define

   ~~~math
   e_+=\frac{a+b}{\sqrt{2+2t}},\qquad
   e_-=\frac{a-b}{\sqrt{2-2t}}.
   ~~~

   Choose a unit vector $`e_0`$ orthogonal to both in the same laboratory setting.
3. Measure the third qutrit in the basis $`e_+,(e_-+e_0)/\sqrt{2},(e_--e_0)/\sqrt{2}`$. With the complete three-outcome record, return the leading eigenray of the posterior score matrix below. Fix phase and eigenspace tie rules in the reference frame before rotating the full receiver.

For the rank-one projectors $`A,B,C`$ of a complete history, define the scaled posterior ray matrix

~~~math
M(A,B,C)=360\int P_f
(1-\operatorname{tr}(AP_f))
(1-\operatorname{tr}(BP_f))
(1-\operatorname{tr}(CP_f))\,df,
~~~

where Haar ray measure has total mass one. Outcome weights from the POVMs and the likelihood factor $`1/8`$ from $`\rho_f^{\otimes3}`$ enter outside $`M`$. Maximizing posterior fidelity over a guessed ray gives $`\lambda_{\max}(M)`$. Expansion of the Haar moments through order four yields

~~~math
\begin{aligned}
M={}&\bigl(47+5\sum_{X\lt Y}\operatorname{tr}(XY)
          -2\operatorname{Re}\operatorname{tr}(ABC)\bigr)I\\
&-19(A+B+C)-\operatorname{tr}(BC)A\\
&-\operatorname{tr}(AC)B-\operatorname{tr}(AB)C\\
&+5\sum_{X\lt Y}(XY+YX)
 -\sum_{\pi\in S_3}X_{\pi(1)}X_{\pi(2)}X_{\pi(3)},
\end{aligned}
~~~

where $`(X_1,X_2,X_3)=(A,B,C)`$ and the pair sums run over the three unordered pairs. This uses the Haar identity $`\int P_f^{\otimes k}df=\Pi_{\mathrm{sym}}^{(k)}/\binom{k+2}{2}`$.

For an arbitrary pair of first outcomes define $`t=|\langle a,b\rangle|`$ and use the same $`(e_+,e_-,e_0)`$ basis wherever $`t\lt1`$. At $`t=1`$, complete $`e_+`$ arbitrarily and use the continuous formula. Write $`p,q,r`$ for the squared components of $`C`$ in this basis, so $`p+q+r=1`$. Up to conjugation by the phases of its ray coordinates, the three diagonal entries of $`M`$ are

~~~math
\begin{aligned}
m_+&=28+10t^2-14t-5(t-1)^2p+(5-4t-t^2)q,\\
m_-&=28+10t^2+14t+(5+4t-t^2)p-5(t+1)^2q,\\
m_0&=47+5t^2+(5+4t-t^2)p\\
   &\quad +(5-4t-t^2)q-(19+t^2)r.
\end{aligned}
~~~

The three upper-triangular off-diagonal entries are

~~~math
\begin{aligned}
M_{+-}&=-\sqrt{pq}\,[9+3t^2-(1-t^2)e^{2i\phi}],\\
M_{+0}&=-2(t^2-2t+7)\sqrt{pr},\\
M_{-0}&=-2(t^2+2t+7)\sqrt{qr}.
\end{aligned}
~~~

Here $`\phi`$ is the relative phase between the first two components, with the sign convention chosen by the conjugating diagonal matrix. Cases with a zero component follow by continuity. Define

~~~math
\begin{aligned}
T(t)&=\frac{31t^2+22t+235}{2},\\
\Delta(t)&=\frac{65t^4+372t^3+366t^2-828t+1625}{4},\\
h(t)&=T(t)+\sqrt{\Delta(t)}.
\end{aligned}
~~~

For third outcome $`e_+`$ the $`e_0`$ diagonal entry is $`52+4t+4t^2`$. The two remaining outcomes have the same spectrum and an eigenvalue in the $`(-,0)`$ block equal to half the block trace plus half its eigenvalue gap. At $`t=1/\sqrt{3}`$ these eigenvalues are maximal by the conditional converse below, and their sum across the three outcomes is $`h(t)`$. The nine first and second histories have this same overlap. Their total Haar fidelity, including the likelihood factor, is $`9h(t)/(8\cdot 360)=h(t)/320`$. Haar rotating the entire receiver before the first measurement makes this fidelity constant across all true rays.

## Converse for arbitrary adaptive POVMs

A rank-one refinement of every one-copy POVM preserves completeness. The refined record can reproduce the original protocol and also permits finer subsequent decisions. It therefore suffices to bound protocols with rank-one effects $`w_X X`$ and arbitrary outcome sets. Sums below can also be read as integrals with respect to the trace measure of a POVM. Haar average fidelity upper-bounds worst-case fidelity.

Hold the first two effect rays fixed. Suppose a diagonal matrix $`D(t)`$ satisfies

~~~math
M(A,B,C)\preceq\operatorname{tr}(D(t)C)I
\quad\text{for every rank-one }C.
~~~

Completeness of the third POVM bounds its conditional sum of leading eigenvalues, weighted by the effect strengths, by $`\operatorname{tr}D(t)`$. We construct such a bound with trace at most $`g(t)=g_0+g_2t^2`$, where $`g`$ represents the tangent to $`h(\sqrt{x})`$ at $`x=1/3`$:

~~~math
\begin{aligned}
t_*&=\frac{1}{\sqrt{3}},& g_2&=\frac{h'(t_*)}{2t_*},\\
g_0&=h(t_*)-\frac{g_2}{3}.
\end{aligned}
~~~

Given first ray $`A`$, the second rank-one POVM satisfies $`\sum_B w_B=3`$ and $`\sum_B w_B t^2=\operatorname{tr}(A)=1`$. Thus the weighted conditional score is at most $`3g_0+g_2=3h(t_*)`$. Summing the first strengths gives a second factor of three. Dividing by $`8\cdot360`$ gives the upper fidelity bound $`h(t_*)/320`$.

### Conditional dual on the main interval

For $`1/5\le t\le1`$ set $`d_+=52+4t+4t^2`$. On the face $`p=0`$, put $`r=1-q`$ and define $`l(q)=m_-`$, $`n(q)=m_0`$ and $`m=2(t^2+2t+7)`$. The larger eigenvalue in the $`(-,0)`$ block is

~~~math
z(q)=\frac{l(q)+n(q)
+\sqrt{(l(q)-n(q))^2+4m^2q(1-q)}}{2}.
~~~

Use $`d_-=z(1/2)+z'(1/2)/2`$ and $`d_0=z(1/2)-z'(1/2)/2`$. These weights give equality on the two equal-mixture outcomes and on $`e_+`$. Their sum is $`h(t)`$.

The following finite polynomial certificate proves dual feasibility. The [exact verifier](../verification/check_adaptive_single_copy.py) derives the coefficients from the displayed matrix and checks their signs by rational root isolation. Write $`L=\operatorname{tr}(D(t)C)I-M`$. Its principal minors are affine in $`\cos(2\phi)`$ because the only complex off-diagonal entry is $`L_{+-}`$. The determinant uses its square modulus and its real part with real coefficients. The two endpoint phases therefore suffice.

- The three diagonal entries and the two $`2\times2`$ minors that include the $`+`$ coordinate have nonnegative coefficients in $`p,q,r`$ after homogenization using $`p+q+r=1`$.
- The other $`2\times2`$ minor equals a nonnegative multiple of $`(q-r)^2`$ on $`p=0`$. Its additional terms involving $`p`$ have nonnegative coefficients.
- On $`p=0`$ the full determinant is $`L_{++}`$ times that last minor. The extra terms of degree at least two in $`p`$ have nonnegative coefficients. The degree-one term is $`p(c_1q^2+c_2qr+c_3r^2)`$. Both end coefficients are nonnegative on the whole interval. On $`[1/5,2/5]`$ the verifier checks $`4c_1c_3-c_2^2\ge0`$. On $`[2/5,1]`$ it checks $`c_2\ge0`$.

For each sign check, after clearing positive denominators the expression has the form $`a(t)+b(t)\sqrt{\Delta(t)}`$ with rational polynomials. Every possible zero is a zero of $`a^2-b^2\Delta`$. The verifier isolates those roots in rational intervals, tests the sign exactly at the isolation bounds and between them, and uses continuity. This covers the full continuum of overlaps, squared moduli and phases.

### Tangent and small-overlap endpoint

The main-interval trace satisfies $`h(t)\le g(t)`$. First, $`g(t)-T(t)>0`$ on $`[0,1]`$. The polynomial

~~~math
[g(t)-T(t)]^2-\Delta(t)
=(t-t_*)^2(at^2+bt+c)
~~~

has a double zero by tangency. Exact rational enclosures of the radicals in its coefficients verify $`a>0`$, $`2a+b\lt0`$ and $`a+b+c>0`$. The quadratic is decreasing and positive on $`[0,1]`$, which proves the inequality after taking the positive square root.

At $`t=0`$ a separate feasible dual is $`D(0)=\operatorname{diag}(523/10,523/10,337/10)`$. In the orthonormal basis of the observed rays and their perpendicular ray, the score diagonal is $`(28-4p+4q,\ 28+4p-4q,\ 52-24r)`$. The off-diagonal entries after phase conjugation are $`-10\sqrt{pq},-14\sqrt{pr},-14\sqrt{qr}`$. At fixed $`r`$, the diagonal entries and the two minors involving the perpendicular coordinate are affine in $`p-q`$. The remaining minor and full determinant are affine in $`pq`$. Checking the endpoint masses $`p=0,(1-r)/2,1-r`$ therefore suffices. The verifier checks the resulting univariate polynomials on $`0\le r\le1`$. The trace of this dual is $`1383/10`$.

For a fixed third ray in the $`(e_+,e_-,e_0)`$ coordinates, $`M`$ is matrix convex in $`t`$. The coefficient matrix of $`t^2`$ has diagonal entries at least $`5,5,4`$ and off-diagonal row sums at most $`3,3,2`$ in absolute value. Interpolating the endpoint duals at $`0`$ and $`1/5`$ gives a feasible dual throughout that small-overlap interval. Its trace interpolates between $`1383/10`$ and $`h(1/5)`$. The slack from $`g`$ at each endpoint exceeds $`g_2/100`$ by the same rational enclosures, and $`g_2/100`$ bounds the maximum excess of the secant of $`g`$ over $`g`$. Thus this interpolated dual also has trace at most $`g(t)`$.

## Reproduction and scope

Run `python verification/check_adaptive_single_copy.py` with the pinned SymPy dependency. The verifier checks an independent monomial expansion, symbolic score entries, the dual certificate and both ends of its domain, the tangent enclosure and the final radical value. No numerical optimizer or sampled ray grid enters the certificate.

The theorem concerns a finite, global ray decision and a fixed budget of ideal single-copy apparatus calls. [Flat-projector tomography](https://arxiv.org/abs/2510.07699) and [adaptive bounded-size tomography](https://arxiv.org/abs/2609.10514v2) establish sample-complexity statements for different loss and accuracy regimes. The [earlier PPT bound](finite-budget.md#3-a-certificate-covering-every-adaptive-one-copy-strategy) remains an independent, weaker certificate. The [finite-control implementation](implementation.md) and [paid calibration](calibration.md) refer to separate pair-receiver constructions.
