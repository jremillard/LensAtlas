"""US9268122B2/embodiment-1: three freeform mirrors used off axis. Optiland 0.7.1.

The paraxial tools of Optiland cannot follow the off-axis beam, so the focal length comes from a
chief ray that is tilted a little in x.
"""

import json
import math

import numpy as np
from optiland.optic import Optic
from optiland.rays import RealRays
from scipy.optimize import newton

INF = np.inf
WAVE = 0.55
FIELD_Y = -10.0

# radius, distance to the next surface, K
MIRRORS = [
    (-794.2319697, -139.873, -7.45441151),
    (257.9886841, 84.992, -0.34802184),  # stop
    (386.6887801, -85.414, -19.29884842),
]

TERMS = {  # powers of x and y: coefficients of surfaces 1, 2, 3
    (0, 1): (7.340832e-03, -1.99697292e-01, -8.4234843e-02),
    (2, 0): (1.1016e-04, -3.296752e-03, -4.737493e-03),
    (0, 2): (-5.09972e-04, -6.989087e-03, -4.749666e-03),
    (2, 1): (5.5789531e-07, -1.9538487e-06, -1.2831834e-06),
    (0, 3): (-6.1761984e-07, -2.8779308e-05, -3.4279386e-06),
    (4, 0): (-2.7607128e-10, -9.448786e-08, -1.9965925e-08),
    (2, 2): (-3.844617e-09, -2.4621298e-07, -2.858172e-08),
    (0, 4): (2.6788063e-09, 2.7636424e-07, 1.5682997e-07),
    (4, 1): (-4.7744225e-12, -7.4539496e-10, -3.1135397e-11),
    (2, 3): (4.8865466e-12, -2.7376614e-09, -2.3756684e-10),
    (0, 5): (-1.2584172e-11, 1.1386414e-08, 1.1136538e-09),
    (6, 0): (-1.1562329e-14, -9.1533262e-12, -4.3993354e-12),
    (4, 2): (2.126875e-14, -3.4125882e-11, -1.089272e-11),
    (2, 4): (-4.3909505e-16, 4.5002836e-12, -5.9049331e-12),
    (0, 6): (3.6354825e-14, 2.5113825e-10, 1.0527961e-11),
}


def array(x):
    return np.asarray(x, dtype=float).ravel()


lens = Optic("US9268122B2/embodiment-1")
lens.surfaces.add(index=0, z=-INF)
z = 0.0
for i, (radius, thickness, conic) in enumerate(MIRRORS, start=1):
    coefficients = np.zeros((7, 7))
    for (p, q), values in TERMS.items():
        coefficients[p, q] = values[i - 1]
    lens.surfaces.add(
        index=i, z=z, surface_type="polynomial", radius=radius, conic=conic,
        coefficients=coefficients, material="mirror", is_stop=i == 2,
    )  # fmt: skip
    z += thickness
lens.surfaces.add(index=4, z=z)
lens.wavelengths.add(WAVE, is_primary=True)

M, N = math.sin(math.radians(FIELD_Y)), math.cos(math.radians(FIELD_Y))


def trace(x, y, tan_x=0.0):
    """Rays through (x, y) on the plane z = -200, the central field turned by tan_x in x."""
    x, y = np.atleast_1d(x).astype(float), np.atleast_1d(y).astype(float)
    one = np.ones_like(x)
    k = 1 / math.sqrt(1 + (tan_x * N) ** 2)
    rays = RealRays(x, y, -200.0 * one, tan_x * N * k * one, M * k * one, N * k * one, one, WAVE * one)
    lens.surfaces.trace(rays)
    return rays


def stop_height(y):
    trace(0.0, y)
    return float(array(lens.surfaces.y)[2])


# The chief ray meets the vertex of the stop.
start = -200.0 * M / N
chief = newton(stop_height, start, tol=1e-10)

TAN_X = 1e-4


def stop_x(x):
    trace(x, chief, TAN_X)
    return float(array(lens.surfaces.x)[2])


# The system is symmetric in x: one tilted chief ray is enough, y at the stop stays 0 to first order.
rays = trace(newton(stop_x, -200.0 * TAN_X, tol=1e-12), chief, TAN_X)
print(json.dumps({"f": abs(float(array(rays.x)[0])) / TAN_X}))
