"""US12000980B2/embodiment-2: miniature camera lens, 6 elements, 2.916 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.916 / 2.25
HALF_FIELD = 43.765

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.225, None),  # 1: stop
    (1.0, 0.404, (1.544, 56.08)),
    (3.417, 0.04, None),
    (13.498, 0.191, (1.6913, 19.24)),
    (4.009, 0.152, None),  # 5
    (24.205, 0.222, (1.6173, 26.22)),
    (-23.039, 0.196, None),
    (232.359, 0.191, (1.6497, 21.45)),
    (8.34, 0.37, None),
    (2.913, 0.455, (1.544, 56.06)),  # 10
    (-4.545, 0.351, None),
    (-1.549, 0.268, (1.5352, 56.11)),
    (2.726, 0.1, None),
    (INF, 0.11, (1.5168, 64.17)),
    (INF, 0.25, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.1035, 1.2206e-01, 3.2901e-01, -3.5282e+00, 2.5424e+01, -1.1445e+02, 3.132e+02, -5.1072e+02, 4.3778e+02, -1.4816e+02),
    3: (4.5589, -2.415e-01, -1.0374e-01, -9.7797e-01, 1.9499e+01, -1.1991e+02, 3.8019e+02, -6.3735e+02, 5.1539e+02, -1.5725e+02),
    4: (245.77, -1.4466e-01, 3.2026e-01, -1.0609e-01, 1.1336e+01, -8.1668e+01, 2.7518e+02, -4.5843e+02, 3.7642e+02, -1.4447e+02),
    5: (-48.96, 1.6403e-01, 1.333e+00, -1.7322e+01, 1.9884e+02, -1.3629e+03, 5.7351e+03, -1.4474e+04, 2.0152e+04, -1.1793e+04),
    6: (1494.7, -2.6568e-01, 1.545e+00, -2.105e+01, 1.7821e+02, -1.0331e+03, 3.8994e+03, -9.1085e+03, 1.1799e+04, -6.3087e+03),
    7: (672.58, -3.1417e-01, 8.2802e-01, -1.7526e+00, -3.1789e+01, 2.9866e+02, -1.304e+03, 3.1729e+03, -4.1575e+03, 2.3111e+03),
    8: (98548.0, -7.8273e-01, 1.5543e+00, -1.7343e+00, -2.4425e+01, 1.7251e+02, -5.9256e+02, 1.1495e+03, -1.2113e+03, 5.3519e+02),
    9: (-733.87, -6.0829e-01, 1.3375e+00, -3.6345e+00, 8.3772e+00, -1.4199e+01, 1.6241e+01, -1.1269e+01, 4.1607e+00, -6.2014e-01),
    10: (-27.814, -1.8392e-01, 2.0331e-01, -6.7537e-01, 1.4079e+00, -1.862e+00, 1.4195e+00, -5.9693e-01, 1.2913e-01, -1.1248e-02),
    11: (5.7181, -2.0377e-01, 1.911e-01, -3.1927e-01, 8.1337e-01, -1.1423e+00, 8.3597e-01, -3.2963e-01, 6.6843e-02, -5.4827e-03),
    12: (-1.5932, -8.9037e-01, 1.6894e+00, -1.5957e+00, 9.2938e-01, -3.4979e-01, 8.5393e-02, -1.3092e-02, 1.1486e-03, -4.4108e-05),
    13: (-68.192, -4.2949e-01, 6.9812e-01, -6.3674e-01, 3.6582e-01, -1.3966e-01, 3.5453e-02, -5.7579e-03, 5.4031e-04, -2.2172e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12000980B2/embodiment-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "even_asphere",
            "conic": conic,
            "coefficients": [0.0, *terms],  # starts with r^2
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
