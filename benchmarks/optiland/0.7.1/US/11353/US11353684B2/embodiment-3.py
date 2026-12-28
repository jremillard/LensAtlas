"""US11353684B2/embodiment-3: miniature camera lens, 6 elements, 3.736 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.736 / 2.1
HALF_FIELD = 38.53

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.03, None),  # 1: stop
    (3.8837, 0.23, (1.6713, 19.24)),
    (2.3493, 0.03, None),
    (1.8204, 0.7, (1.5445, 55.99)),
    (-7.6162, 0.285, None),  # 5
    (3.2539, 0.245, (1.6713, 19.24)),
    (2.7093, 0.538, None),
    (-2.3903, 0.896, (1.5449, 55.93)),
    (-1.396, 0.03, None),
    (6.476, 0.634, (1.5352, 56.09)),  # 10
    (-5.6612, 0.48, None),
    (-1.9594, 0.255, (1.883, 40.77)),
    (5.4389, 0.08, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-24.007, -9.7229e-02, 4.7065e-02, -9.082e-02, -1.8226e-02, 2.6077e-01, -3.3977e-01, 1.453e-01),
    3: (-40.012, -5.1409e-02, 6.2098e-02, -2.3925e-01, 3.9334e-01, -3.475e-01, 1.1916e-01, 4.1485e-03),
    4: (-21.222, 1.1543e-01, 4.635e-02, -1.3648e-01, 1.4802e-01, -7.0228e-02, -9.3861e-04, 8.3797e-03),
    5: (18.844, -7.4829e-02, 6.5584e-02, 5.7895e-02, -1.9409e-01, 3.0976e-01, -2.5256e-01, 7.4787e-02),
    6: (0.33111, -2.5399e-01, -5.0766e-04, 7.4839e-02, -1.8741e-02, -2.9076e-02, 2.5796e-02, -1.3586e-02),
    7: (-6.0954, -1.4492e-01, -1.1408e-02, 3.5576e-02, 7.9175e-03, -8.5107e-03, -1.0262e-02, 7.7892e-03),
    8: (2.5002, 1.4155e-02, -3.0816e-02, 1.9079e-03, -1.9419e-02, -6.7632e-03, 8.3724e-03, 6.6601e-03),
    9: (-2.4832, -8.716e-02, 1.4609e-02, -7.6971e-03, -5.1836e-05, -1.0511e-03, -2.8592e-05, 4.5588e-04),
    10: (11.845, -4.9638e-02, 1.3629e-03, -2.2011e-03, -2.2258e-04, 2.7859e-04, 7.3994e-05, -3.8877e-05),
    11: (6.3254, 8.9323e-03, -1.5997e-02, 1.2261e-03, 2.2396e-04, 1.2588e-06, -4.3116e-06, 4.6685e-06),
    12: (-6.2449, -4.7995e-02, 1.9862e-03, 4.8478e-04, -2.2348e-04, -3.0331e-05, 1.9351e-06, 4.4082e-06),
    13: (3.1739, -5.4785e-02, 1.0727e-02, -1.6178e-03, 4.5346e-05, 8.1035e-06, 2.9151e-07, -1.2368e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11353684B2/embodiment-3")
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
