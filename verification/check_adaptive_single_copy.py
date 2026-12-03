#!/usr/bin/env python3
"""Verify the exact three-qutrit adaptive score without a numerical optimizer."""

from itertools import permutations, product
from math import isqrt

import sympy as sp

from check_finite_budget import haar_moment, require


t, radical = sp.symbols("t radical", real=True)
p, q, r = sp.symbols("p q r", nonnegative=True)
RATIONAL = sp.Rational
ZERO = sp.Integer(0)
ONE = sp.Integer(1)
CUTOFF = RATIONAL(1, 5)
MIDPOINT = RATIONAL(2, 5)
RADICAND = (65*t**4 + 372*t**3 + 366*t**2 - 828*t + 1625)/4
ROOT_POLY = sp.Poly(radical**2 - RADICAND, radical)


def project(ray):
    return ray * ray.adjoint()


def posterior_score(first, second, third):
    """Return 360 times the unnormalized Haar posterior ray matrix."""
    ordered = list(permutations((first, second, third)))
    pairs = [(first, second, third), (first, third, second), (second, third, first)]
    traces = [(sp.trace(x*y), z) for x, y, z in pairs]
    scalar = 47 + 5*sum(value for value, _ in traces)
    scalar -= sp.trace(first*second*third) + sp.trace(second*first*third)
    score = scalar*sp.eye(3) - 19*(first + second + third)
    score -= sum((value*z for value, z in traces), sp.zeros(3))
    score += 5*sum((x*y + y*x for x, y, _ in pairs), sp.zeros(3))
    return score - sum((x*y*z for x, y, z in ordered), sp.zeros(3))


def check_haar_score():
    """Check all nine entries against independent monomial integration."""
    z = sp.symbols("z0:3")
    w = sp.symbols("w0:3")
    ray = sp.Matrix(z) * sp.Matrix(w).T
    first = project(sp.Matrix([3, 4, 0]))/25
    second = project(sp.Matrix([3, -4*sp.I, 0]))/25
    third = project(sp.Matrix([2+sp.I, 1, 1-sp.I]))/8
    likelihood = sp.Poly(
        sp.prod(1-sp.trace(effect*ray) for effect in (first, second, third)),
        *z, *w,
    )
    expected = sp.zeros(3)
    for (i, j), (exponents, coefficient) in product(
        product(range(3), repeat=2), likelihood.terms()
    ):
        ket = list(exponents[:3])
        bra = list(exponents[3:])
        ket[i] += 1
        bra[j] += 1
        if ket == bra:
            expected[i, j] += 360*coefficient*haar_moment(ket)
    require((posterior_score(first, second, third) - expected).applyfunc(sp.simplify)
            == sp.zeros(3), "Independent Haar moment expansion")


def raw_matrix(diagonal, phase):
    """Score in the symmetric/antisymmetric/orthogonal laboratory basis.

    The input third ray has squared coordinates (p,q,r). Conjugation by the
    diagonal phase of that ray makes entries 13 and 23 real. At the two
    phase endpoints, entry 12 has coefficient `phase` times sqrt(p*q).
    """
    upper, lower, orthogonal = diagonal
    return sp.Matrix([
        [upper, -phase*sp.sqrt(p*q), -2*(t*t - 2*t + 7)*sp.sqrt(p*r)],
        [-phase*sp.sqrt(p*q), lower, -2*(t*t + 2*t + 7)*sp.sqrt(q*r)],
        [-2*(t*t - 2*t + 7)*sp.sqrt(p*r), -2*(t*t + 2*t + 7)*sp.sqrt(q*r), orthogonal],
    ])


def check_basis_form(diagonal):
    coherence = sp.symbols("u", real=True)
    first = sp.Matrix([[(1+t)/2, coherence, 0], [coherence, (1-t)/2, 0], [0, 0, 0]])
    second = sp.diag(1, -1, 1)*first*sp.diag(1, -1, 1)
    x, y, z = sp.symbols("x y z", nonnegative=True)
    phase = sp.symbols("phase")
    input_phase = sp.diag(1, phase, 1)
    inverse_phase = sp.diag(1, 1/phase, 1)
    third = input_phase*project(sp.Matrix([x, y, z]))*inverse_phase
    score = inverse_phase*posterior_score(first, second, third)*input_phase
    expected = sp.diag(*diagonal)
    expected[0, 1] = -(9+3*t*t-(1-t*t)*phase**2)*sp.sqrt(p*q)
    expected[1, 0] = -(9+3*t*t-(1-t*t)*phase**-2)*sp.sqrt(p*q)
    expected[0, 2] = expected[2, 0] = -2*(t*t - 2*t + 7)*sp.sqrt(p*r)
    expected[1, 2] = expected[2, 1] = -2*(t*t + 2*t + 7)*sp.sqrt(q*r)
    expected = expected.subs({p: x*x, q: y*y, r: z*z})
    difference = (score - expected).applyfunc(
        lambda value: sp.expand(value).subs(coherence**2, (1-t*t)/4).expand()
    )
    require(difference == sp.zeros(3), "Score in the three laboratory modes")


def check_positive_polynomial(ordinary, irrational, square, left, right):
    """Certify a(t)+b(t)*sqrt(square(t)) >= 0 by exact root isolation."""
    candidate_zeros = ordinary**2 - square*irrational**2
    if candidate_zeros.is_zero:
        require(ordinary.is_zero and irrational.is_zero, "Identically zero norm")
        return

    def is_nonnegative(at):
        a = ordinary.eval(at)
        b = irrational.eval(at)
        if a >= 0 and b >= 0:
            return True
        if a <= 0 and b <= 0:
            return a == b == 0
        return a*(a*a-b*b*square.eval(at)) >= 0

    boundaries = {left, right}
    for (lower, upper), _ in candidate_zeros.intervals(
        eps=RATIONAL(1, 100000), inf=left, sup=right
    ):
        require(left <= lower <= upper <= right, "Isolating interval bounds")
        boundaries.update((lower, upper))
    boundaries = sorted(boundaries)
    test_points = boundaries + [(a+b)/2 for a, b in zip(boundaries, boundaries[1:])]
    for at in test_points:
        require(is_nonnegative(at), f"Negative certificate sign at {at}")


def reduce_radical(expr):
    numerator, denominator = sp.fraction(sp.together(expr))
    return sp.rem(sp.Poly(numerator, radical), ROOT_POLY).as_expr(), denominator


def check_nonnegative(expr, left=CUTOFF, right=ONE):
    """Certify sign of a rational expression in t and its positive radical."""
    numerator, denominator = reduce_radical(expr)
    require(sp.Poly(denominator, t).count_roots(left, right) == 0
            and denominator.subs(t, left) > 0, "Positive radical denominator")
    check_positive_polynomial(
        sp.Poly(numerator.coeff(radical, 0), t), sp.Poly(numerator.coeff(radical, 1), t),
        sp.Poly(RADICAND, t), left, right,
    )


def check_identically_zero(expr, description):
    numerator, _ = reduce_radical(expr)
    require(numerator == 0, description)


def diagonal_coefficients(diagonal):
    """Dual weights from equality at e+ and tangency at the equal mixture."""
    lower = diagonal[1].subs({p: 0, r: 1-q})
    orthogonal = diagonal[2].subs({p: 0, r: 1-q})
    quarter = RATIONAL(1, 4)
    half = RATIONAL(1, 2)
    midpoint_difference = (lower-orthogonal).subs(q, half)
    derivative_difference = sp.diff(lower-orthogonal, q)
    coupled = 2*(t*t+2*t+7)
    require(sp.expand(midpoint_difference**2 + coupled**2 - RADICAND) == 0,
            "Radicand of the attaining eigenvalue")
    center = (lower+orthogonal).subs(q, half)/2 + radical/2
    tilt = sp.diff(lower+orthogonal, q)*quarter
    tilt += midpoint_difference*derivative_difference*radical/(4*RADICAND)
    weight_plus = diagonal[2].subs({p: 1, q: 0, r: 0})
    return weight_plus, center+tilt, center-tilt


def principal_minors_2(matrix):
    return [sp.expand(matrix[i, i]*matrix[j, j] - matrix[i, j]*matrix[j, i])
            for i, j in ((0, 1), (0, 2), (1, 2))]


def check_conditional_converse(diagonal, weights):
    """Check all phase and simplex constraints for t in [1/5,1]."""
    square = sp.Poly(RADICAND, t)
    require(square.count_roots(CUTOFF, ONE) == 0 and square.eval(ONE) > 0,
            "Positive radicand throughout the conditional interval")
    score_bound = sum(weight*mass for weight, mass in zip(weights, (p, q, r)))
    checked = 0
    homogeneous = [d + d.subs({p: 0, q: 0, r: 0})*(p+q+r-1) for d in diagonal]
    for coefficient_12 in (4*t*t+8, 2*t*t+10):
        score = raw_matrix(homogeneous, coefficient_12)
        dual = score_bound*sp.eye(3) - score
        first_minor, second_minor, third_minor = principal_minors_2(dual)
        for expr in list(dual.diagonal()) + [first_minor, second_minor]:
            for coefficient in sp.Poly(expr, p, q, r).coeffs():
                check_nonnegative(coefficient)
                checked += 1

        third_coefficients = sp.Poly(third_minor, p, q, r)
        q_squared = third_coefficients.coeff_monomial(q*q)
        face = third_minor.subs(p, 0)
        for coefficient in sp.Poly(face - q_squared*(q-r)**2, q, r).coeffs():
            check_identically_zero(coefficient, "2x2 minor on the p=0 face")
        check_nonnegative(q_squared)
        for exponent, coefficient in third_coefficients.terms():
            if exponent[0] > 0:
                check_nonnegative(coefficient)
                checked += 1

        determinant = sp.Poly(sp.expand(dual.det()), p, q, r)
        # On p=0 the first row and column decouple. The determinant is the
        # product of its first diagonal entry and the already checked 2x2 minor.
        for exponent, coefficient in determinant.terms():
            if exponent[0] >= 2:
                check_nonnegative(coefficient)
                checked += 1
        first = determinant.coeff_monomial(p*q*q)
        mixed = determinant.coeff_monomial(p*q*r)
        last = determinant.coeff_monomial(p*r*r)
        check_nonnegative(first)
        check_nonnegative(last)
        check_nonnegative(4*first*last-mixed*mixed, CUTOFF, MIDPOINT)
        check_nonnegative(mixed, MIDPOINT, ONE)
        checked += 5
    return checked


def check_orthogonal_dual():
    """Exact bound at t=0, in the basis of the two observed orthogonal rays."""
    zero, one = sp.Poly(0, r), sp.Poly(1, r)
    weight = RATIONAL(523, 10)*(1-r) + RATIONAL(337, 10)*r
    for first_mass in (ZERO, (1-r)/2, 1-r):
        second_mass = 1-r-first_mass
        x = weight-28+4*(first_mass-second_mass)
        y = weight-28-4*(first_mass-second_mass)
        z = weight-52+24*r
        first_two = 100*first_mass*second_mass
        first_third = 196*first_mass*r
        second_third = 196*second_mass*r
        cycle = 3920*first_mass*second_mass*r
        for minor in (x, y, z, x*y-first_two, x*z-first_third, y*z-second_third,
                      x*y*z-first_two*z-first_third*y-second_third*x+cycle):
            check_positive_polynomial(sp.Poly(minor, r), zero, one, ZERO, ONE)

    # Verify basis change, and that the minor checks above cover all masses.
    orthogonal_basis = sp.Matrix([[1, 1, 0], [1, -1, 0], [0, 0, sp.sqrt(2)]])/sp.sqrt(2)
    a = project(sp.Matrix([1, 0, 0]))
    b = project(sp.Matrix([0, 1, 0]))
    x, y, z = sp.symbols("x y z", nonnegative=True)
    third = project(sp.Matrix([x, y, z]))
    expected = sp.Matrix([
        [28-4*x*x+4*y*y, -10*x*y, -14*x*z],
        [-10*x*y, 28+4*x*x-4*y*y, -14*y*z],
        [-14*x*z, -14*y*z, 47+5*x*x+5*y*y-19*z*z],
    ])
    observed = posterior_score(a, b, third)
    require((observed-expected).applyfunc(sp.simplify) == sp.zeros(3),
            "Orthogonal posterior form")

    # For fixed r, the first-third and second-third minors are affine in
    # the signed imbalance, while the other two depend affinely on p*q.
    x = weight-28+4*(p-q)
    y = weight-28-4*(p-q)
    z = weight-52+24*r
    minors = (x*y-100*p*q, x*y*z-100*p*q*z-196*p*r*y-196*q*r*x+3920*p*q*r)
    for minor in minors:
        symmetric, leftover, _ = sp.symmetrize(minor, [p, q], formal=True)
        require(leftover == 0 and sp.total_degree(symmetric, sp.Symbol("s2")) <= 1,
                "Affine dependence on the product of the two masses")


def add(first, second):
    return first[0]+second[0], first[1]+second[1]


def neg(interval):
    return -interval[1], -interval[0]


def mul(first, second):
    candidates = [a*b for a, b in product(first, second)]
    return min(candidates), max(candidates)


def inv(interval):
    require(interval[0]*interval[1] > 0, "Interval division excludes zero")
    return 1/interval[1], 1/interval[0]


def constant(x):
    x = RATIONAL(x)
    return x, x


def interval_eval(expr, variable, interval):
    bound = constant(0)
    for coefficient in sp.Poly(expr, variable).all_coeffs():
        bound = add(mul(bound, interval), constant(coefficient))
    return bound


def interval_sqrt(interval):
    require(interval[0] > 0, "Interval square root has positive endpoints")
    scale = 10**18
    bounds = [isqrt(int(value*scale**2)) for value in interval]
    return RATIONAL(bounds[0], scale), RATIONAL(bounds[1]+1, scale)


def check_outer_envelope(diagonal, weights):
    """Certify the tangent bound and its extension through small overlap."""
    polynomial = (31*t*t+22*t+235)/2
    check_identically_zero(sum(weights)-polynomial-radical, "Conditional dual trace")
    contact = interval_sqrt(constant(RATIONAL(1, 3)))
    root = interval_sqrt(interval_eval(RADICAND, t, contact))
    derivative = add(interval_eval(sp.diff(polynomial, t), t, contact),
                     mul(interval_eval(sp.diff(RADICAND, t), t, contact),
                         inv(mul(constant(2), root))))
    slope = mul(derivative, inv(mul(constant(2), contact)))
    intercept = add(add(interval_eval(polynomial, t, contact), root),
                    neg(mul(slope, constant(RATIONAL(1, 3)))))
    leading = add(slope, constant(-RATIONAL(31, 2)))
    offset = add(intercept, constant(-RATIONAL(235, 2)))
    min_bound = add(offset, neg(mul(constant(RATIONAL(121, 4)), inv(leading))))
    require(leading[0] > 0 and min_bound[0] > 0, "Positive unsquared tangent bound")

    # The squared difference has a double zero at t=1/sqrt(3) by its value
    # and derivative. The remaining quadratic is decreasing and positive on [0,1].
    a = add(mul(leading, leading), constant(-RATIONAL(65, 4)))
    cubic = add(mul(constant(-22), leading), constant(-93))
    b = add(cubic, mul(mul(constant(2), contact), a))
    quadratic = add(constant(RATIONAL(59, 2)), mul(constant(2), mul(leading, offset)))
    c = add(add(quadratic, mul(mul(constant(2), contact), b)),
            neg(mul(constant(RATIONAL(1, 3)), a)))
    require(a[0] > 0 and add(mul(constant(2), a), b)[1] < 0
            and add(add(a, b), c)[0] > 0, "Positive outer tangent polynomial")

    zero_gap = add(intercept, constant(-RATIONAL(1383, 10)))
    cutoff_score = add(constant(polynomial.subs(t, CUTOFF)),
                       interval_sqrt(constant(RADICAND.subs(t, CUTOFF))))
    cutoff_gap = add(add(intercept, mul(slope, constant(CUTOFF**2))), neg(cutoff_score))
    interpolation_cost = mul(slope, constant(CUTOFF**2/4))
    require(slope[0] > 0 and min(zero_gap[0], cutoff_gap[0]) > interpolation_cost[1],
            "Strict small-overlap interpolation bound")

    # Derive the diagonal coefficients of t^2. Off-diagonal magnitudes are
    # <= 4 sqrt(p*q), 2 sqrt(p*r), 2 sqrt(q*r). Each row sum is <= 3,3,2.
    coefficients = [sp.Poly(d, t).coeff_monomial(t*t) for d in diagonal]
    require(coefficients == [10-5*p-q, 10-p-5*q, 5-p-q-r],
            "Matrix convexity of the posterior in the observed overlap")


def check_attaining_value(diagonal, weights):
    """Check the two measurement branches and read out the exact value."""
    for mass in ({p: 1, q: 0, r: 0}, {p: 0, q: RATIONAL(1, 2), r: RATIONAL(1, 2)}):
        score = raw_matrix(diagonal, 4*t*t+8).subs(mass)
        value = sum(w*v for w, v in zip(weights, (p, q, r))).subs(mass)
        check_identically_zero((value*sp.eye(3)-score).det(), "Attaining eigenvalue")
    contact = sp.sqrt(3)/3
    fidelity = ((31*t*t+22*t+235)/2 + sp.sqrt(RADICAND)).subs(t, contact)/320
    expected = RATIONAL(23, 60) + (11*sp.sqrt(3)+sp.sqrt(3947-528*sp.sqrt(3)))/960
    require(sp.simplify(fidelity-expected) == 0, "Closed-form minimax fidelity")
    return expected


def main():
    diagonal = (
        28 + 10*t*t - 14*t - 5*(t-1)**2*p + (5-4*t-t*t)*q,
        28 + 10*t*t + 14*t + (5+4*t-t*t)*p - 5*(t+1)**2*q,
        47 + 5*t*t + (5+4*t-t*t)*p + (5-4*t-t*t)*q - (19+t*t)*r,
    )
    check_haar_score()
    check_basis_form(diagonal)
    weights = diagonal_coefficients(diagonal)
    checked = check_conditional_converse(diagonal, weights)
    check_orthogonal_dual()
    check_outer_envelope(diagonal, weights)
    value = check_attaining_value(diagonal, weights)
    print(f"Certified {checked} conditional inequalities at the two phase endpoints.")
    print(f"Exact adaptive fidelity: {value}")
    print(f"Optimal adaptive risk: {sp.N(1-value, 18)}")


if __name__ == "__main__":
    main()
