"""US11966018B2/embodiment-3: miniature camera lens, 9 elements, 4.754 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.754 / 1.95
HALF_FIELD = 42.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.082, None),  # 1: stop
    (11.645, 0.353, (1.5444, 55.82)),
    (-19.893, 0.03, None),
    (6.062, 0.328, (1.67, 19.39)),
    (6.662, 0.253, None),  # 5
    (-28.742, 0.551, (1.5346, 55.69)),
    (-5.108, 0.097, None),
    (-5.606, 0.29, (1.661, 20.53)),
    (25.686, 0.304, None),
    (10.779, 0.576, (1.5444, 55.82)),  # 10
    (-9.433, 0.05, None),
    (16.283, 0.33, (1.661, 20.53)),
    (19.13, 0.874, None),
    (-2.403, 0.99, (1.5346, 55.69)),
    (-1.261, 0.033, None),  # 15
    (2.196, 0.425, (1.5661, 37.71)),
    (1.47, 0.167, None),
    (3.193, 0.65, (1.5444, 55.82)),
    (1.795, 1.1, None),
    (INF, 0.21, (1.5168, 64.17)),  # 20
    (INF, 0.571, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (45.518, 1.787e-02, 3.0125e-04, -2.6184e-02, 5.9799e-02, -7.4823e-02, 5.5318e-02, -2.3782e-02, 5.3614e-03, -4.6308e-04),
    3: (-99.0, 8.1912e-02, -2.2315e-01, 5.1053e-01, -8.4213e-01, 9.8274e-01, -7.8993e-01, 4.1484e-01, -1.274e-01, 1.7268e-02),
    4: (16.576, 1.4421e-02, -1.8059e-01, 4.2304e-01, -6.7978e-01, 7.6998e-01, -6.018e-01, 3.1021e-01, -9.4353e-02, 1.2683e-02),
    5: (-38.629, -2.1337e-02, -4.9587e-03, 1.8789e-03, 2.2952e-02, -2.5787e-02, 3.8015e-03, 1.352e-02, -8.7642e-03, 1.5859e-03),
    6: (56.561, -2.7817e-02, -1.4289e-02, -8.3225e-03, 3.8351e-02, -5.1159e-02, 3.2086e-02, -7.1258e-03, 0.0, 0.0),
    7: (9.4769, -2.8017e-02, -4.6433e-02, 6.6127e-02, -6.4182e-02, 3.6161e-02, -9.2939e-03, 6.43e-04, 0.0, 0.0),
    8: (11.463, -4.3176e-02, -1.7446e-02, 7.2456e-02, -1.1774e-01, 1.2289e-01, -9.3189e-02, 4.9664e-02, -1.6029e-02, 2.2569e-03),
    9: (-97.539, -5.6969e-02, 2.3877e-02, -7.4081e-03, -5.9182e-03, 5.1992e-03, -1.6948e-03, 2.1388e-04, 0.0, 0.0),
    10: (-69.69, -2.0456e-02, 1.961e-02, -2.9763e-02, 2.1939e-02, -1.0381e-02, 2.6336e-03, -2.5758e-04, 0.0, 0.0),
    11: (20.401, -3.2396e-02, 5.091e-02, -5.7039e-02, 3.1486e-02, -8.9421e-03, 1.0069e-03, -1.2001e-06, 0.0, 0.0),
    12: (25.454, -5.6317e-02, 1.9722e-02, -3.2169e-02, 1.8885e-02, -6.5747e-03, 2.8729e-03, -1.2689e-03, 2.9383e-04, -2.4795e-05),
    13: (-20.04, -2.2334e-02, -1.1855e-02, 2.7818e-03, -1.6608e-03, 1.9721e-03, -9.6966e-04, 2.3631e-04, -2.8967e-05, 1.4542e-06),
    14: (-5.8951, -2.6956e-02, 6.5249e-03, -2.5857e-03, 5.5471e-04, -3.3745e-05, 0.0, 0.0, 0.0, 0.0),
    15: (-2.5938, -3.101e-02, 2.3059e-03, 9.9627e-05, -1.1317e-05, 8.2321e-06, 0.0, 0.0, 0.0, 0.0),
    16: (-2.9108, -5.4064e-02, 1.5445e-02, -3.6133e-03, 7.3986e-04, -1.2135e-04, 1.3622e-05, -9.5438e-07, 3.7713e-08, -6.4338e-10),
    17: (-4.8803, 6.9406e-02, -5.4209e-02, 1.7107e-02, -3.0601e-03, 3.3865e-04, -2.3845e-05, 1.0509e-06, -2.668e-08, 2.9975e-10),
    18: (-4.4714, 1.1609e-01, -7.3589e-02, 2.1229e-02, -3.6224e-03, 3.8865e-04, -2.6468e-05, 1.1117e-06, -2.6305e-08, 2.6858e-10),
    19: (-0.86872, -3.7391e-02, 2.3265e-04, 1.0348e-03, -2.5039e-04, 3.0402e-05, -2.1572e-06, 9.0268e-08, -2.0683e-09, 2.0025e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11966018B2/embodiment-3")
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
