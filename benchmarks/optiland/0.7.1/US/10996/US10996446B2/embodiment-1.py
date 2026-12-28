"""US10996446B2/embodiment-1: miniature camera lens, 6 elements, 3.344 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.344 / 2.2
HALF_FIELD = 41.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.12, None),  # 1: stop
    (1.585, 0.209, (1.671, 19.243)),
    (1.186, 0.101, None),
    (1.993, 0.27, (1.702, 41.239)),
    (3.948, 0.115, None),  # 5
    (2.292, 0.416, (1.545, 55.987)),
    (14.102, 0.357, None),
    (-6.983, 0.358, (1.535, 56.093)),
    (-2.223, 0.47, None),
    (-0.729, 0.256, (1.671, 19.243)),  # 10
    (-1.075, 0.03, None),
    (1.916, 1.047, (1.72, 41.978)),
    (1.772, 0.761, None),
    (INF, 0.21, (1.517, 64.167)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.5811, -1.3233e-01, 1.4603e-01, -1.9325e-01, 1.6846e-02, 1.8122e-01, 1.2108e-01, -2.818e-01),
    3: (-2.3493, -1.3911e-01, 2.3685e-01, -1.6341e-01, -3.6442e-01, 2.4341e-01, 7.8048e-01, -8.4112e-01),
    4: (2.5659, -1.8366e-01, 2.2607e-01, -1.2629e-01, -1.4265e-01, -1.0464e-01, -6.3672e-02, 2.7315e-01),
    5: (-105.03, 4.0404e-02, 1.3694e-02, 1.7016e-01, 6.4834e-02, -4.3759e-01, -4.2912e-01, 8.2968e-01),
    6: (0.43671, -1.4163e-01, 2.3605e-01, -1.6618e-01, -5.3424e-02, 1.7481e-02, 9.4277e-02, -1.5675e-01),
    7: (-52.603, -1.0168e-01, -3.1763e-02, -1.8606e-02, -2.2816e-02, 2.6149e-02, -2.4513e-02, -4.0378e-02),
    8: (2.644, -1.4159e-01, -5.4512e-02, -1.5799e-02, -2.1074e-02, 8.3737e-02, 7.5342e-02, -5.6623e-02),
    9: (2.7413, -6.8638e-02, 8.385e-03, -3.2204e-03, -4.0724e-03, 3.1526e-02, 3.0316e-02, -1.181e-02),
    10: (-3.5923, -6.1779e-02, -1.3632e-02, -7.7234e-03, 9.154e-03, 1.95e-03, -6.5685e-03, -1.8536e-03),
    11: (-2.9632, -8.3783e-03, -1.1743e-02, 6.963e-03, 2.8602e-03, 1.1371e-03, 6.8053e-04, -1.2802e-04),
    12: (-18.927, -1.1023e-01, 1.5656e-02, 1.0438e-03, 7.9441e-05, -1.6211e-05, -1.6527e-05, 2.0684e-06),
    13: (-6.8539, -5.3044e-02, 1.2305e-02, -2.1541e-03, 1.5335e-04, 2.5522e-06, -7.0944e-07, -3.0936e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10996446B2/embodiment-1")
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
