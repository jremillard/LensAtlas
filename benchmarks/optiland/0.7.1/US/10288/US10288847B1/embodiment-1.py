"""US10288847B1/embodiment-1: miniature camera lens, 6 elements, 3.785 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.785 / 2.1
HALF_FIELD = 38.235

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.076, None),  # 1: stop
    (2.3082, 0.23, (1.7225, 29.23)),
    (1.7189, 0.03, None),
    (1.8506, 0.54, (1.5445, 55.99)),
    (-8.2196, 0.684, None),  # 5
    (-5.7085, 0.313, (1.6713, 19.24)),
    (125.5667, 0.212, None),
    (-2.5372, 0.669, (1.5449, 55.93)),
    (-1.722, 0.03, None),
    (3.3724, 0.598, (1.5352, 56.09)),  # 10
    (-9.5927, 0.729, None),
    (-1.9901, 0.23, (1.5352, 56.09)),
    (4.2835, 0.141, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.8576, -5.9269e-02, -3.1631e-02, 2.0074e-02, -1.1129e-01, 2.3073e-01, -2.2163e-01, 8.2067e-02),
    3: (-3.2738, -2.1613e-02, 6.4955e-03, -2.3133e-01, 3.8992e-01, -3.6623e-01, 1.6449e-01, -2.2873e-02),
    4: (-5.312, 1.0864e-01, 1.52e-02, -1.1855e-01, 1.7805e-01, -6.8567e-02, -1.6167e-02, 9.868e-03),
    5: (-63.194, -3.4057e-02, 1.6882e-03, 1.2363e-01, -1.907e-01, 3.1889e-01, -2.4761e-01, 5.7949e-02),
    6: (27.812, -1.8396e-01, -1.1542e-03, 8.0828e-02, -3.4957e-02, -1.9694e-02, 3.6266e-02, -2.3171e-02),
    7: (-72.143, -1.4007e-01, 1.2474e-02, 1.9226e-02, 3.0785e-03, 4.5635e-04, -5.1448e-03, 1.3026e-03),
    8: (2.6744, 8.6698e-02, -6.1543e-02, 1.4519e-02, 8.6636e-03, -1.2785e-03, -2.877e-03, 1.8669e-03),
    9: (-3.7688, -8.1249e-02, 2.0946e-02, -5.4172e-03, -2.0584e-03, -5.3608e-04, 9.6625e-05, 2.2263e-04),
    10: (2.1281, -4.4276e-02, 3.3929e-03, -2.6664e-03, -6.835e-04, 1.2293e-04, 5.4855e-05, -1.1458e-05),
    11: (21.638, 1.0208e-02, -9.8242e-03, 2.3907e-04, 2.1096e-04, 3.1446e-05, 4.3104e-06, 1.1489e-06),
    12: (-1.0607, -4.5323e-02, 9.0626e-03, 1.3609e-03, -4.2904e-05, -2.1219e-05, -2.7337e-06, 4.0223e-07),
    13: (-5.9966, -5.197e-02, 1.352e-02, -1.6023e-03, 5.768e-06, 9.0369e-06, 5.9301e-07, -1.1742e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10288847B1/embodiment-1")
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
