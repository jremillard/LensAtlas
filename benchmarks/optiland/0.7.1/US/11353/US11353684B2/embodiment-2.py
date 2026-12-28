"""US11353684B2/embodiment-2: miniature camera lens, 6 elements, 3.803 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.803 / 2.1
HALF_FIELD = 38.13

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.01, None),  # 1: stop
    (2.7623, 0.23, (1.6713, 19.24)),
    (1.7384, 0.03, None),
    (1.6089, 0.672, (1.5445, 55.99)),
    (-11.843, 0.366, None),  # 5
    (2.7105, 0.229, (1.6713, 19.24)),
    (2.4396, 0.575, None),
    (-2.4344, 0.68, (1.5449, 55.93)),
    (-1.3805, 0.03, None),
    (7.1982, 0.604, (1.5352, 56.09)),  # 10
    (-5.7864, 0.43, None),
    (-1.774, 0.265, (1.816, 46.62)),
    (6.1108, 0.102, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-19.655, -3.453e-02, 1.3568e-02, -1.5749e-01, 7.7478e-02, 2.9037e-01, -4.3862e-01, 1.8406e-01),
    3: (-18.785, 5.8762e-04, 2.398e-02, -2.5835e-01, 4.1975e-01, -3.2296e-01, 8.5695e-02, 1.277e-02),
    4: (-14.887, 1.1226e-01, 5.6157e-02, -1.4444e-01, 1.4894e-01, -6.6728e-02, -1.6609e-03, 8.1766e-03),
    5: (23.635, -7.293e-02, 6.2546e-02, 6.3136e-02, -1.9185e-01, 3.0402e-01, -2.5251e-01, 7.6887e-02),
    6: (3.9704, -2.6329e-01, -1.0223e-02, 5.0423e-02, -1.1935e-02, -1.0964e-02, 7.8042e-03, -1.4738e-02),
    7: (-3.3554, -1.522e-01, -1.5466e-02, 4.6049e-02, 8.152e-03, -9.5198e-03, -1.2323e-02, 7.7402e-03),
    8: (2.65, 2.3538e-02, -3.9761e-02, -4.0487e-03, -1.961e-02, -1.8564e-03, 1.0267e-02, 3.9338e-03),
    9: (-2.5904, -9.2304e-02, 1.2504e-02, -1.1838e-02, -1.2292e-03, -1.2118e-03, 4.5944e-05, 9.4304e-04),
    10: (16.177, -6.8142e-02, -2.3199e-03, -1.3419e-03, 1.7026e-04, 3.9101e-04, 3.7361e-05, -5.92e-05),
    11: (8.567, -1.292e-02, -1.7151e-02, 1.6157e-03, 4.1002e-04, -3.5864e-05, -1.5799e-05, 1.8363e-05),
    12: (-5.2821, -5.5391e-02, 1.8995e-03, 5.0627e-04, -2.5397e-04, -1.7861e-05, 5.6041e-06, 6.9935e-06),
    13: (4.5671, -5.3073e-02, 1.0469e-02, -1.6594e-03, 4.3103e-05, 9.4227e-06, 3.8864e-07, -1.625e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11353684B2/embodiment-2")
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
