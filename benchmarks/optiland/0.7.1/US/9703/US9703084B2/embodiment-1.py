"""US9703084B2/embodiment-1: two freeform mirrors and a tilted flat stop mirror. Optiland 0.7.1.

The coordinate breaks are turned into global vertex positions. The paraxial tools of Optiland
cannot follow the off-axis beam, so the focal length comes from a chief ray that is tilted a
little in x.
"""

import json
import math

import numpy as np
from optiland.optic import Optic
from optiland.rays import RealRays
from scipy.optimize import newton

INF = np.inf
WAVE = 10.0
FIELD_Y = -14.0

STOP_Z = -127.722
MIRROR2_Z = STOP_Z + 121.183
IMAGE_Z = MIRROR2_Z - 206.455
IMAGE_Y = -180.163
STOP_TILT = -24.78  # deg, same sense as the table
IMAGE_TILT = -18.32

TERMS = {  # powers of x and y: coefficients of surfaces 1 and 6
    (0, 1): (-6.4880997149e-01, -3.6959918412e-01),
    (2, 0): (-8.4098683492e-04, -8.2111490156e-05),
    (0, 2): (-1.333329356e-03, -1.1026138669e-04),
    (2, 1): (9.2509319707e-06, -2.1257440194e-06),
    (0, 3): (8.1672537673e-07, -2.1580606917e-06),
    (4, 0): (-1.6110371752e-08, -1.581962015e-08),
    (2, 2): (-1.459829389e-07, -3.4614018946e-08),
    (0, 4): (-1.3753088937e-08, -1.8856063917e-08),
    (4, 1): (5.411761351e-10, -2.4395788322e-11),
    (2, 3): (6.3061780739e-10, -5.2376958965e-11),
    (0, 5): (-2.3734235891e-11, -2.8843154276e-11),
}


def array(x):
    return np.asarray(x, dtype=float).ravel()


def freeform(number):
    coefficients = np.zeros((6, 6))
    for (p, q), values in TERMS.items():
        coefficients[p, q] = values[number]
    return {"surface_type": "polynomial", "coefficients": coefficients, "material": "mirror"}


lens = Optic("US9703084B2/embodiment-1")
lens.surfaces.add(index=0, z=-INF)
lens.surfaces.add(index=1, z=0.0, radius=183.213171, conic=-0.0293511225, **freeform(0))
lens.surfaces.add(index=2, z=STOP_Z, rx=math.radians(STOP_TILT), material="mirror", is_stop=True)
lens.surfaces.add(index=3, z=MIRROR2_Z, radius=-290.0501444, conic=-2.872462318, **freeform(1))
lens.surfaces.add(index=4, y=IMAGE_Y, z=IMAGE_Z, rx=math.radians(IMAGE_TILT))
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
