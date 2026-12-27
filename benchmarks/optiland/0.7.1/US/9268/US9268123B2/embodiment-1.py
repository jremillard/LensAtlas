"""US9268123B2/embodiment-1: three freeform mirrors used off axis. Optiland 0.7.1.

The paraxial tools of Optiland cannot follow the off-axis beam, so the focal length comes from
two parallel rays in XZ beside the chief ray of the central field.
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
    (100000.0, -164.115, 0.0),
    (-178.3434038, 166.115, 3.771722555),  # stop
    (-144.0414309, -162.385, -0.571866727),
]

TERMS = {  # powers of x and y: coefficients of surfaces 1, 2, 3
    (0, 1): (-4.479404465e-02, -9.495795402e-02, -7.401456903e-02),
    (2, 0): (-3.329547026e-04, 5.206118939e-04, 1.10993467e-03),
    (0, 2): (-5.089175666e-04, 8.321411971e-05, 1.0745535e-03),
    (2, 1): (-2.875421153e-07, -7.590923035e-06, -9.865942866e-07),
    (0, 3): (3.905997414e-07, -3.672849665e-06, -7.966880396e-07),
    (4, 0): (-9.187067977e-10, 9.194444332e-09, 2.4670794544e-09),
    (2, 2): (-1.386345655e-09, -1.436477579e-08, 4.29670106e-09),
    (0, 4): (-9.59336907e-10, -2.518497282e-08, 1.670677609e-09),
    (4, 1): (3.312490128e-13, -8.518009935e-10, -1.72828948e-11),
    (2, 3): (1.068840597e-14, -1.448729163e-09, -3.271768197e-11),
    (0, 5): (2.981424695e-15, -5.742544243e-10, -1.448168246e-11),
}


def array(x):
    return np.asarray(x, dtype=float).ravel()


lens = Optic("US9268123B2/embodiment-1")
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


def trace(x, y):
    """Parallel rays of the central field through (x, y) on the plane z = -200."""
    x, y = np.atleast_1d(x).astype(float), np.atleast_1d(y).astype(float)
    one = np.ones_like(x)
    rays = RealRays(x, y, -200.0 * one, 0 * one, M * one, N * one, one, WAVE * one)
    lens.surfaces.trace(rays)
    return rays


def stop_height(y):
    trace(0.0, y)
    return float(array(lens.surfaces.y)[2])


# The chief ray meets the vertex of the stop.
start = -200.0 * M / N
chief = newton(stop_height, start, tol=1e-10)

H = 0.01
rays = trace([H, -H], [chief, chief])
direction = np.c_[array(rays.L), array(rays.M), array(rays.N)]
print(json.dumps({"f": 2 * H / float(np.linalg.norm(direction[0] - direction[1]))}))
