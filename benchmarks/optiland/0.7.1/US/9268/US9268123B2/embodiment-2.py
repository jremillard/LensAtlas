"""US9268123B2/embodiment-2: three freeform mirrors used off axis. Optiland 0.7.1.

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
WAVE = 10.0
FIELD_Y = -14.5

# radius, distance to the next surface, K
MIRRORS = [
    (INF, -169.524, 0.0),
    (-183.7414537, 166.524, 3.600757791),  # stop
    (-188.7144601, -163.657, -0.192915447),
]

TERMS = {  # powers of x and y: coefficients of surfaces 1, 2, 3
    (0, 1): (-5.364677289e-02, -9.014206275e-02, -6.673790345e-02),
    (2, 0): (-2.802389614e-04, 5.974521478e-04, 3.181341995e-04),
    (0, 2): (-4.917279604e-04, 3.781771968e-05, 2.685200967e-04),
    (2, 1): (-2.743858983e-07, -6.5388532e-06, -8.674466513e-07),
    (0, 3): (3.731785913e-07, -2.99935307e-06, -6.837474152e-07),
    (4, 0): (-8.176179189e-10, 6.461501718e-09, 8.911014429e-11),
    (2, 2): (-1.230682638e-09, -2.122881499e-08, -4.855329097e-10),
    (0, 4): (-8.89269268e-10, -3.237190787e-08, -6.38227215e-10),
    (4, 1): (6.549420181e-35, -6.61169757e-10, -1.294202378e-11),
    (2, 3): (5.584623337e-34, -1.127245302e-09, -2.407155556e-11),
    (0, 5): (0.0, -4.249403507e-10, -9.626719602e-12),
}


def array(x):
    return np.asarray(x, dtype=float).ravel()


lens = Optic("US9268123B2/embodiment-2")
lens.surfaces.add(index=0, z=-INF)
z = 0.0
for i, (radius, thickness, conic) in enumerate(MIRRORS, start=1):
    coefficients = np.zeros((6, 6))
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
    rays = RealRays(
        x, y, -200.0 * one, tan_x * N * k * one, M * k * one, N * k * one, one, WAVE * one
    )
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
