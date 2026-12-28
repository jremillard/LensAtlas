"""US11209622B2/embodiment-3: miniature camera lens, 6 elements, 3.924 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.924 / 2.1
HALF_FIELD = 39.395

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1, None),  # 1: stop
    (2.137, 0.22, (1.6713, 19.24)),
    (2.559, 0.03, None),
    (3.38, 0.649, (1.5449, 55.93)),
    (-4.431, 0.125, None),  # 5
    (133.597, 0.22, (1.6713, 19.24)),
    (2.979, 0.401, None),
    (3.189, 0.506, (1.651, 21.51)),
    (3.732, 0.38, None),
    (-36.737, 0.622, (1.5449, 55.93)),  # 10
    (-1.295, 0.39, None),
    (-3.69, 0.392, (1.5449, 55.93)),
    (1.687, 0.741, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.3844, -2.4095e-02, -3.852e-02, -3.768e-03, -1.3636e-02, -5.6652e-03, 3.1338e-02, -1.3484e-02),
    3: (-2.7074, -2.8767e-02, -1.4437e-02, -1.3996e-02, -2.7735e-03, 9.7611e-03, 6.4897e-03, -5.7728e-03),
    4: (2.119, 4.023e-03, 2.5264e-02, -2.6044e-03, -4.7352e-05, -3.3684e-03, -1.758e-03, 1.1197e-03),
    5: (-3.3962, 5.5372e-03, -4.0032e-02, 1.5691e-02, 7.9312e-03, -1.6087e-03, -2.9712e-03, 7.9092e-04),
    6: (0.0, -4.4628e-02, -1.2486e-03, 1.2341e-02, 5.951e-03, 6.1514e-04, -8.8532e-04, 1.1602e-04),
    7: (-13.917, -3.7513e-03, 1.3647e-02, 8.4698e-03, -2.7925e-03, 2.2765e-04, 1.6871e-03, 7.7087e-04),
    8: (0.16369, -5.5362e-02, 1.458e-02, 1.6371e-04, -1.2024e-03, -3.0856e-04, 5.0238e-06, -2.1525e-05),
    9: (-0.018252, -5.1923e-02, 2.8348e-03, 1.2029e-03, -2.6422e-05, -2.3177e-04, -9.1907e-05, 1.1025e-06),
    10: (0.0, -3.2688e-02, -2.6317e-03, -6.5292e-04, -5.8092e-04, -1.8029e-04, -1.4624e-05, 2.8886e-05),
    11: (-3.8908, -2.9877e-02, 1.326e-02, 1.2755e-03, -1.3262e-04, -4.412e-05, -9.1364e-06, 4.9257e-07),
    12: (0.0, -1.5195e-02, 2.9851e-03, 2.7413e-04, 1.9017e-05, -1.1809e-06, -5.925e-07, -5.8214e-08),
    13: (-10.047, -2.8199e-02, 3.6309e-03, -3.9023e-04, -1.2271e-05, 1.5301e-06, 2.1021e-07, -7.5296e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11209622B2/embodiment-3")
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
