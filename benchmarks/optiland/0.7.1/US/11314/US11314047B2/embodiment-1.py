"""US11314047B2/embodiment-1: miniature camera lens, 6 elements, 5.414 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.414 / 1.75
HALF_FIELD = 36.035

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.492, None),  # 1: stop
    (2.582, 0.71, (1.5444, 55.82)),
    (8.726, 0.55, None),
    (11.609, 0.275, (1.6701, 19.39)),
    (8.261, 0.439, None),  # 5
    (-9.013, 0.76, (1.5444, 55.82)),
    (-3.172, 0.505, None),
    (-1.86, 0.7, (1.6449, 22.54)),
    (-3.592, 0.069, None),
    (6.214, 1.294, (1.5444, 55.82)),  # 10
    (-2.43, 0.45, None),
    (-8.355, 0.671, (1.5444, 55.82)),
    (2.084, 0.597, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.36, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.3049, -4.5231e-06, -8.3568e-07, 2.7193e-06, 4.7318e-06, 1.4135e-06, -3.794e-07, -3.0966e-07, -1.5461e-07, -6.5531e-08),
    3: (-0.41669, 9.9806e-06, -3.3963e-05, -1.0078e-05, -9.6337e-07, -1.1711e-06, -9.8394e-07, -6.6703e-07, -4.0667e-07, -2.327e-07),
    4: (64.122, -1.567e-02, 5.5348e-03, -8.2551e-04, -3.9831e-04, 3.9841e-04, -1.9534e-04, 5.5421e-05, -1.3533e-05, -2.1572e-06),
    5: (36.759, -1.4609e-02, 4.7535e-03, 1.6e-03, -4.3372e-03, 3.8357e-03, -2.1159e-03, 7.0816e-04, -1.3164e-04, 1.098e-05),
    6: (45.76, -2.9301e-02, -3.3187e-03, 2.0368e-02, -8.4376e-02, 1.4701e-01, -1.4772e-01, 8.6731e-02, -2.774e-02, 3.7385e-03),
    7: (3.0886, -2.448e-02, 3.75e-04, 7.5972e-03, -1.5224e-02, 1.3474e-02, -7.0154e-03, 2.1945e-03, -3.8079e-04, 2.8484e-05),
    8: (-3.1513, -5.2459e-02, 1.4458e-02, -9.1768e-03, 7.7385e-03, -6.0981e-03, 3.0729e-03, -8.4159e-04, 1.1549e-04, -6.2938e-06),
    9: (-1.8033, -2.1236e-02, 2.3581e-03, -4.6413e-04, 2.6648e-04, -1.4514e-04, 4.6001e-05, -7.4513e-06, 5.8275e-07, -1.715e-08),
    10: (-67.053, 9.6946e-03, -7.6364e-03, 1.8847e-03, 6.5338e-05, -1.8584e-04, 5.5552e-05, -8.2643e-06, 6.283e-07, -1.912e-08),
    11: (-5.2483, 1.7947e-02, -5.3824e-03, 4.6275e-04, 3.0063e-04, -1.0172e-04, 1.3694e-05, -9.3452e-07, 3.158e-08, -4.0977e-10),
    12: (-2.6217, -2.2637e-02, 7.3252e-04, 1.0249e-03, -2.0762e-04, 1.9988e-05, -1.1228e-06, 3.7705e-08, -7.0352e-10, 5.7016e-12),
    13: (-6.5011, -1.7793e-02, 3.6144e-03, -5.3778e-04, 5.5262e-05, -3.7972e-06, 1.6024e-07, -3.695e-09, 3.6347e-11, -3.1233e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11314047B2/embodiment-1")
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
