"""Deterministic checks for pooled dark-direction measurements (NumPy)."""
import numpy as np

def outer(a):
    return np.outer(a, a.conj())

def unit(a):
    return a / np.linalg.norm(a)

def check():
    rng = np.random.default_rng(98413)
    for d in (4, 9, 25, 64):
        draw = lambda n: rng.standard_normal((n, d)) + 1j*rng.standard_normal((n, d))
        for m in (2, int(np.sqrt(d)), d):
            u = unit(draw(1)[0])
            Q, _ = np.linalg.qr(draw(d))
            r = Q[:, 0]
            w = lambda a: abs(np.vdot(a, u))**2
            z = w(r)*r
            for e in Q.T[1:]:
                x, y = [(w((r+b*e)/np.sqrt(2))-w((r-b*e)/np.sqrt(2)))/2
                        for b in (1, 1j)]
                z += (x + 1j*y)*e
            assert np.linalg.norm(z - outer(u)@r) < 1e-12
            # Random high-rank effect mixtures test both simultaneous constraints.
            effects = []
            for i in range(m):
                effects.append(sum(outer(v) for v in Q.T[i::m]))
            mixed = [0.72*E+0.28*effects[(i+1)%m] for i,E in enumerate(effects)]
            D = np.zeros((d,d), dtype=complex)
            for E in mixed:
                t = E.trace().real
                a = np.vdot(u,E@u).real
                b = np.linalg.norm(E@u)**2
                assert (b-a*a)/(t-a) <= b/t+1e-12
                D += E@E/t
            assert np.linalg.eigvalsh(D)[-1] <= 1+1e-12 and D.trace().real <= m+1e-12
    # The three qubit Pauli bases form an exact complex projective 2-design.
    u = unit(np.array([1,2j,3-1j]))
    v = u[:2]
    ports = [np.array([1,0]), np.array([0,1])] + [unit(np.array([1,a])) for a in (1,-1,1j,-1j)]
    mean = sum(outer(a)*(1-abs(np.vdot(a,v))**2)/2 for a in ports)/6
    assert np.allclose(mean, (np.eye(2)/2-(np.vdot(v,v)*np.eye(2)+outer(v))/6)/2)
    print("Dark direction: effect, polarization and pooled second moments passed.")

if __name__ == "__main__":
    check()
