"""US11156807B2/embodiment-1: miniature camera lens, 6 elements, 3.488 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.488 / 1.8
HALF_FIELD = 41.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.276, None),  # 1: stop
    (1.944, 0.423, (1.5445, 55.99)),
    (3.574, 0.06, None),
    (2.075, 0.371, (1.6614, 20.41)),
    (1.921, 0.327, None),  # 5
    (10.838, 0.563, (1.5445, 55.99)),
    (20.469, 0.11, None),
    (3.294, 0.285, (1.6355, 23.97)),
    (2.11, 0.127, None),
    (8.802, 0.939, (1.5445, 55.99)),  # 10
    (-1.193, 0.496, None),
    (-8.46, 0.462, (1.5352, 56.12)),
    (1.444, 0.555, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.073, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.0923, -6.2098e-03, -9.4218e-03, 4.9921e-02, -6.4138e-02, 3.717e-02, 0.0, 0.0),
    3: (-60.255, -1.2909e-01, 3.0598e-01, -3.5028e-01, 2.4565e-01, -7.241e-02, 0.0, 0.0),
    4: (1.1236, -3.2925e-01, 3.9438e-01, -3.6537e-01, 1.1058e-01, 8.917e-02, -7.892e-02, 0.0),
    5: (0.0072834, -9.1434e-02, 1.3055e-02, 1.155e-01, -2.1666e-01, 1.6837e-01, -5.7493e-02, 0.0),
    6: (82.963, -2.7929e-02, -4.5716e-02, 1.6788e-03, 1.1311e-02, -3.6604e-02, 0.0, 0.0),
    7: (-89.993, -2.2034e-01, 2.7492e-01, -3.4691e-01, 6.7841e-02, 1.8345e-01, -1.651e-01, 4.5772e-02),
    8: (4.3939, -5.1487e-01, 5.6503e-01, -5.771e-01, 2.4645e-01, 1.3777e-02, -2.2592e-02, 0.0),
    9: (-12.346, -2.9677e-01, 3.7993e-01, -3.7308e-01, 2.3806e-01, -1.0202e-01, 2.8453e-02, -3.692e-03),
    10: (-89.998, -1.1934e-01, 1.112e-01, -4.2471e-02, -9.3641e-03, 1.0396e-02, -1.8507e-03, 0.0),
    11: (-5.1001, -1.9806e-01, 2.247e-01, -2.0792e-01, 1.3214e-01, -4.5969e-02, 8.0454e-03, -5.6219e-04),
    12: (-90.0, -9.7791e-02, 2.5093e-02, -1.1595e-03, -1.7275e-04, -7.2184e-06, 5.2195e-06, -3.3385e-07),
    13: (-5.3678, -6.6034e-02, 2.6944e-02, -8.2081e-03, 1.6557e-03, -2.1373e-04, 1.5562e-05, -4.7483e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11156807B2/embodiment-1")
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
