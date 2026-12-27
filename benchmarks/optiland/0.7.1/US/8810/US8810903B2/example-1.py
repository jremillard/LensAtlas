"""US8810903B2/example-1: six freeform mirrors for EUV lithography, NA 0.5. Optiland 0.7.1.

Optiland cannot aim rays through this system, so the rays are set up here: a cone about the ray
that meets the vertex of mirror 3.
"""

import json
import math

import numpy as np
from optiland.optic import Optic
from optiland.rays import RealRays
from scipy.optimize import fsolve, minimize_scalar

WAVELENGTH = 0.0135
OBJECT_NA = 0.0625
FIELD_Y = 104.0

# radius, distance from the surface before, K, y decenter, rotation about x
MIRRORS = [
    (294.947, 425.42, -8.972907e-01, 68.139, -1.258),
    (681.039, -325.42, -2.722153e-01, -264.855, 25.0),
    (319.431, 690.757, 6.009025e00, 176.907, 1.304),
    (396.876, -244.337, -2.083103e-01, -28.983, 25.0),
    (1749.322, 913.58, 3.438760e01, 101.914, 0.098),
    (834.214, -620.71, 3.027724e-01, 97.59, 0.498),
]
LAST_DISTANCE = 660.71

TERMS = {  # powers of X and Y: coefficients of mirrors 1 to 6
    (2, 0): (-6.723739e-04, -9.397624e-05, -5.616960e-04, -1.596929e-04, 9.008585e-06, 3.436254e-05),
    (0, 2): (-7.259542e-04, -1.245430e-04, -4.962660e-04, -1.209634e-04, 2.711820e-06, 3.328586e-05),
    (2, 1): (-2.611787e-07, 9.438147e-09, -6.471824e-07, -1.397345e-07, -3.166886e-08, 4.403654e-10),
    (0, 3): (1.848873e-07, 2.540415e-08, 4.939085e-07, -1.842875e-07, 5.311486e-09, 6.726500e-10),
    (4, 0): (-5.585253e-10, -3.707750e-11, -2.414232e-08, -1.057114e-10, 9.436063e-10, 1.898115e-12),
    (2, 2): (-1.454988e-09, -1.447610e-10, -4.434814e-08, -5.420267e-11, 1.946694e-09, 4.974829e-12),
    (0, 4): (-5.523329e-09, -2.392090e-11, -1.815299e-08, 4.380159e-10, 9.997897e-10, 3.488151e-12),
    (4, 1): (-1.364069e-12, 1.084325e-15, -3.114225e-11, -1.197000e-12, 5.182403e-14, 4.428526e-16),
    (2, 3): (6.732062e-12, 1.382697e-13, 9.802932e-11, -1.950774e-12, 4.779360e-13, 1.769320e-16),
    (0, 5): (3.635430e-11, 0.0, 7.767198e-11, -1.559300e-12, 3.401358e-13, 4.373202e-16),
    (6, 0): (-2.750390e-15, -9.087823e-17, -9.415776e-13, -4.463189e-16, 1.620585e-15, 9.932173e-19),
    (4, 2): (2.324635e-14, -5.352295e-17, -3.094331e-12, 7.684993e-15, 5.526453e-15, 3.332327e-18),
    (2, 4): (3.956161e-15, -2.030722e-16, -3.217471e-12, 3.107748e-15, 5.847027e-15, 3.759258e-18),
    (0, 6): (-1.092384e-13, -8.567898e-17, -7.281446e-13, -7.204126e-16, 1.552120e-15, 1.038153e-18),
    (6, 1): (-1.179589e-16, 4.377060e-19, -1.789065e-16, -1.451963e-19, 3.245847e-19, 1.324484e-22),
    (4, 3): (-2.570887e-16, 0.0, 1.023466e-14, -4.269245e-17, 1.564405e-18, -9.051915e-22),
    (2, 5): (-8.917936e-17, 7.695621e-21, 1.492914e-14, -1.217398e-17, 2.326082e-18, -1.811267e-22),
    (0, 7): (1.236168e-16, 0.0, 4.771084e-15, 5.163018e-18, 7.533041e-19, 2.904675e-22),
    (8, 0): (7.305784e-20, -2.087892e-22, -4.992347e-17, -9.852110e-22, 5.510114e-21, -9.878544e-26),
    (6, 2): (6.107242e-19, -8.775175e-22, -2.298856e-16, -2.713369e-20, 2.453885e-20, 6.254655e-25),
    (4, 4): (5.443174e-19, -2.629666e-22, -3.296922e-16, 3.809184e-20, 3.817638e-20, 4.270350e-24),
    (2, 6): (-6.091249e-19, -8.692919e-23, -1.689920e-16, 3.730606e-21, 2.483560e-20, 4.657493e-24),
    (0, 8): (-2.536724e-19, 8.059798e-24, -2.318537e-17, -7.839829e-21, 6.692413e-21, 1.504196e-24),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def array(x):
    return np.asarray(x, dtype=float).ravel()


lens = Optic("US8810903B2/example-1")
lens.surfaces.add(index=0, z=0.0)
z = 0.0
for i, (radius, before, conic, decenter, rotation) in enumerate(MIRRORS, start=1):
    z += before
    coefficients = np.zeros((9, 9))
    for (p, q), values in TERMS.items():
        coefficients[p, q] = values[i - 1]
    lens.surfaces.add(
        index=i,
        z=z,
        y=decenter,
        rx=-math.radians(rotation),  # Optiland turns the other way
        surface_type="polynomial",
        radius=radius,
        conic=conic,
        coefficients=coefficients,
        material="mirror",
        is_stop=i == 3,
    )
lens.surfaces.add(index=7, z=z + LAST_DISTANCE)
lens.set_aperture("objectNA", OBJECT_NA)
lens.fields.set_type("object_height")
lens.fields.add(y=FIELD_Y)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def launch(x, y, cos_x, cos_y):
    x, y, cos_x, cos_y = (np.array(v, float).ravel() for v in np.broadcast_arrays(x, y, cos_x, cos_y))
    one = np.ones_like(x)
    rays = RealRays(
        x, y, 0 * one, cos_x, cos_y, np.sqrt(1 - cos_x**2 - cos_y**2), one, WAVELENGTH * one
    )
    lens.surfaces.trace(rays)
    return rays


def stop_miss(cosines, x, y):
    """Where the ray from (x, y) meets mirror 3, in the frame of its vertex."""
    launch(x, y, *cosines)
    tilt = math.radians(MIRRORS[2][4])
    dy = array(lens.surfaces.y)[3] - MIRRORS[2][3]
    dz = array(lens.surfaces.z)[3] - sum(m[1] for m in MIRRORS[:3])
    return array(lens.surfaces.x)[3], dy * math.cos(tilt) - dz * math.sin(tilt)


def principal(x, y):
    """Direction cosines of the ray from (x, y) that meets the vertex of mirror 3."""
    return fsolve(stop_miss, (-1e-4 * x, 0.103), args=(x, y), xtol=1e-12)


def incidence():
    """Angles of incidence of the last traced rays on mirrors 1 to 6, one row for each."""
    direction = np.stack([np.asarray(getattr(lens.surfaces, k), float) for k in "LMN"])
    direction = direction.reshape(3, 8, -1)
    turn = np.einsum("ijk,ijk->jk", direction[:, 0:6], direction[:, 1:7])
    return 90 - np.degrees(np.arccos(np.clip(turn, -1, 1))) / 2


chief = principal(0, FIELD_Y)[1]
image_y = value(launch(0, FIELD_Y, 0, chief).y)
at_center = incidence()[:, 0]

heights = [value(launch(0, y, *principal(0, y)).y) for y in (FIELD_Y - 1, FIELD_Y + 1)]

def cone(x, y):
    """Direction cosines for points (x, y) of a round cone about the principal ray, 1 is its rim."""
    qx, qy = OBJECT_NA * x, OBJECT_NA * y
    return qx, chief * np.sqrt(1 - qx**2 - qy**2) + qy * math.sqrt(1 - chief**2)


radius, turn = np.meshgrid(np.linspace(0.05, 1, 20), np.linspace(0, 2 * np.pi, 361))
launch(0, FIELD_Y, *cone(radius * np.cos(turn), radius * np.sin(turn)))
largest = incidence().max(axis=1)

# Wavefront: path to the foot of the perpendicular from a common image point to each ray.
step = np.arange(-20, 21) / 20
u, v = (t.ravel() for t in np.meshgrid(step, step))
inside = np.hypot(u, v) <= 1
rays = launch(0, FIELD_Y, *cone(u[inside], v[inside]))
points = np.c_[array(rays.x), array(rays.y), array(rays.z)]
directions = np.c_[array(rays.L), array(rays.M), array(rays.N)]
path = array(rays.opd)


def rms(focus):
    target = np.array([0, image_y, points[0, 2] + focus])
    waves = (path + ((target - points) * directions).sum(axis=1)) / (WAVELENGTH * 1e-3)
    terms = np.c_[np.ones(len(waves)), directions[:, :2]]
    return (waves - terms @ np.linalg.lstsq(terms, waves, rcond=None)[0]).std()


out = {
    "mag": abs(heights[1] - heights[0]) / 2,
    "shift": abs(image_y - FIELD_Y),
    "angle0": math.degrees(math.asin(chief)),
}
for i in range(6):
    out[f"inc{i + 1}"] = at_center[i]
for i in range(6):
    out[f"max{i + 1}"] = largest[i]
out["rms"] = minimize_scalar(rms, bounds=(-5e-3, 5e-3), method="bounded").fun
print(json.dumps(out))
