"""US11314052B2/embodiment-3: miniature camera lens, 6 elements, 3.919 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.919 / 2.1
HALF_FIELD = 39.41

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.03, None),  # 1: stop
    (7.941, 0.235, (1.5449, 55.93)),
    (-8.208, 0.03, None),
    (2.632, 0.631, (1.5449, 55.93)),
    (-24.393, 0.04, None),  # 5
    (72.11, 0.22, (1.651, 21.51)),
    (2.911, 0.338, None),
    (4.009, 0.253, (1.651, 21.51)),
    (6.09, 0.513, None),
    (-4.169, 0.438, (1.5449, 55.93)),  # 10
    (-1.264, 0.516, None),
    (-2.046, 0.4, (1.5449, 55.93)),
    (2.929, 0.677, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -1.3842e-01, 1.8071e-01, -3.2629e-02, -3.2656e-03, -3.7657e-03, -4.3633e-02, 3.5317e-02),
    3: (0.0, 1.9069e-02, 1.2613e-01, 3.8551e-02, -8.7913e-02, -8.3792e-03, 2.3771e-02, 1.372e-02),
    4: (1.895, 1.3389e-01, -4.2539e-02, 1.231e-02, -3.8091e-02, -2.3719e-02, 4.4438e-02, -3.0075e-02),
    5: (0.0, -1.1704e-01, 1.4322e-01, -1.8807e-01, 1.4543e-02, 5.6687e-02, 1.0541e-02, -2.5243e-02),
    6: (0.0, -5.2528e-02, 1.9058e-01, -2.1359e-01, -2.199e-02, 6.8345e-02, 1.2979e-01, -8.2812e-02),
    7: (-1.6815, 3.0806e-02, 5.3228e-02, 5.3929e-02, -5.6305e-02, -1.7256e-01, 2.7355e-01, -4.3902e-02),
    8: (1.479, -1.2299e-01, 3.1923e-02, 1.3574e-02, -3.2384e-02, 1.1446e-02, 2.7637e-02, -2.4266e-02),
    9: (3.12, -9.8439e-02, 1.7922e-02, -2.6705e-02, 2.899e-02, 2.8236e-03, -6.1558e-04, -3.0578e-03),
    10: (6.8715, 1.1297e-02, -2.9792e-02, 3.8321e-02, -4.429e-02, 1.8472e-02, -6.3672e-04, -4.0938e-04),
    11: (-3.9135, -3.884e-02, 2.8689e-02, 1.3732e-02, -1.2298e-02, 1.7576e-03, 3.1102e-04, -7.3602e-05),
    12: (-13.649, -9.5591e-02, 4.1313e-02, -7.5597e-03, 6.7013e-04, -1.0251e-05, -3.6599e-06, 2.8915e-07),
    13: (-12.745, -6.7113e-02, 2.408e-02, -6.4858e-03, 8.438e-04, -1.9648e-05, -7.927e-06, 7.0249e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11314052B2/embodiment-3")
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
