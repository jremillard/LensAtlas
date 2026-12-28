"""US11106017B2/embodiment-1: miniature camera lens, 6 elements, 3.598 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.598 / 2
HALF_FIELD = 38.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.12, None),  # 1: stop
    (1.575, 0.217, (1.671, 19.24)),
    (1.184, 0.05, None),
    (1.493, 0.536, (1.545, 55.99)),
    (10.313, 0.12, None),  # 5
    (2.463, 0.27, (1.545, 55.99)),
    (4.015, 0.499, None),
    (-3.859, 0.368, (1.702, 41.24)),
    (-2.371, 0.334, None),
    (-0.813, 0.252, (1.636, 23.97)),  # 10
    (-0.993, 0.03, None),
    (2.847, 0.966, (1.713, 53.87)),
    (1.666, 0.748, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.191, -1.1639e-01, 5.8813e-02, -7.5417e-02, -2.5016e-02, 6.4768e-03, 1.3451e-01, -9.7833e-02),
    3: (-2.1772, -1.2652e-01, 2.1471e-01, -2.3718e-01, -2.1214e-01, 2.9762e-01, 3.259e-01, -3.5685e-01),
    4: (0.83156, -1.6241e-01, 1.7636e-01, -1.5167e-01, -2.1626e-01, 1.2721e-01, 3.854e-01, -2.928e-01),
    5: (-100.0, -1.6707e-01, 1.4101e-01, -9.2865e-02, 7.383e-02, -1.6851e-02, -1.5122e-01, 1.9849e-01),
    6: (-0.94666, -1.6431e-01, 2.0687e-02, -1.6444e-03, 2.0752e-02, -2.3771e-04, -8.9323e-02, 1.0365e-01),
    7: (4.4223, -5.3495e-02, -9.1584e-02, -2.2285e-02, 1.1844e-01, -1.0958e-01, -8.0113e-02, 9.1365e-02),
    8: (0.0, -1.2753e-01, -1.2561e-03, -9.1246e-02, -1.836e-02, 2.8735e-02, -2.67e-02, 9.3018e-03),
    9: (3.2136, -1.0504e-01, 1.7049e-02, 1.983e-02, -2.7265e-02, -3.7442e-03, 6.1025e-03, 1.9229e-02),
    10: (-3.3045, -1.2131e-01, 2.8738e-02, -3.6897e-02, -8.0996e-04, 1.4475e-02, -1.4663e-03, -2.0046e-03),
    11: (-3.1167, 4.4194e-03, -3.0282e-02, 6.8874e-03, 1.477e-03, 8.2775e-04, 3.0504e-04, -1.4323e-04),
    12: (-19.084, -1.0223e-01, 1.8198e-02, -5.5459e-05, 2.534e-05, -1.445e-05, -2.0421e-05, 3.8008e-06),
    13: (-8.895, -4.1467e-02, 8.3241e-03, -1.4567e-03, 1.2276e-04, -3.0515e-06, -3.8166e-07, 3.1942e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11106017B2/embodiment-1")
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
