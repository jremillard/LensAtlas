"""US10558016B2/embodiment-3: miniature camera lens, 6 elements, 3.794 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.794 / 2.1
HALF_FIELD = 38.19

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.05, None),  # 1: stop
    (2.465, 0.24, (1.651, 21.51)),
    (1.447, 0.045, None),
    (1.429, 0.46, (1.5533, 71.68)),
    (29.403, 0.618, None),  # 5
    (5.653, 0.329, (1.651, 21.51)),
    (3.795, 0.346, None),
    (-2.368, 0.569, (1.5352, 56.09)),
    (-1.568, 0.03, None),
    (1.854, 0.313, (1.729, 54.04)),  # 10
    (2.406, 0.965, None),
    (-7.462, 0.3, (1.5352, 56.09)),
    (3.035, 0.182, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-28.413, 7.016e-02, -9.8285e-02, -1.1683e-02, 1.0718e-01, -4.7992e-02, -7.8409e-02, 6.1011e-02),
    3: (-14.309, -2.9158e-02, 1.163e-02, -5.3133e-02, 9.7008e-02, -2.4324e-02, -8.8149e-02, 5.5499e-02),
    4: (-11.0, -2.4109e-02, 7.2227e-02, -2.9226e-02, -3.7077e-03, 5.856e-03, 2.6481e-02, -3.4293e-02),
    5: (-100.0, -5.7206e-02, 1.6211e-02, -1.2398e-04, -1.3998e-02, 3.2638e-02, -1.3616e-03, -2.2513e-02),
    6: (4.1658, -1.7931e-01, -3.5187e-02, 4.2494e-02, -2.717e-02, 1.15e-02, 2.8744e-02, -2.0185e-02),
    7: (3.0802, -1.2283e-01, -7.7428e-03, -1.3866e-02, 9.2511e-03, 4.3717e-03, 1.4564e-03, -1.6634e-03),
    8: (0.64173, 1.7185e-01, -7.1196e-02, -9.3053e-03, -1.8938e-03, 4.6479e-03, 3.329e-03, -1.4177e-03),
    9: (-3.0668, -4.0597e-02, 1.269e-02, 2.4665e-04, -4.4691e-03, 2.5702e-04, 9.0679e-04, -7.7295e-05),
    10: (-0.2256, -8.0788e-02, 8.4664e-03, -8.9315e-04, -8.4415e-04, 1.5097e-04, 1.3313e-05, -6.3646e-06),
    11: (-0.8612, -4.8941e-02, 7.5143e-03, -7.7877e-04, 8.28e-05, -5.8192e-07, -6.6225e-06, 9.2311e-07),
    12: (8.7828, -1.0134e-01, 2.5447e-02, 1.3355e-03, -4.0815e-04, -4.2189e-05, -1.4767e-06, 1.3866e-06),
    13: (-12.401, -5.682e-02, 1.3221e-02, -1.1875e-03, -2.362e-05, 5.0767e-06, -1.3768e-08, -4.243e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10558016B2/embodiment-3")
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
