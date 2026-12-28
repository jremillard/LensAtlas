"""US11221464B2/embodiment-2: miniature camera lens, 6 elements, 3.605 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.605 / 2.05
HALF_FIELD = 42.125

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.05, None),  # 1: stop
    (2.06, 0.352, (1.5449, 55.93)),
    (2.276, 0.104, None),
    (6.575, 0.424, (1.5449, 55.93)),
    (-2.442, 0.03, None),  # 5
    (2.202, 0.285, (1.6713, 19.24)),
    (1.436, 0.453, None),
    (-18.5, 0.228, (1.651, 21.51)),
    (22.025, 0.208, None),
    (-6.166, 0.577, (1.5449, 55.93)),  # 10
    (-1.269, 0.59, None),
    (-64.351, 0.389, (1.5449, 55.93)),
    (1.621, 0.719, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -5.06e-02, -3.0876e-01, 5.091e-01, -2.8475e-03, -1.9813e+00, 2.916e+00, -1.3038e+00),
    3: (0.0, -1.1702e-01, -1.4391e-01, 1.2685e-02, -1.0849e-01, 4.1396e-02, 2.4038e-01, -1.7703e-01),
    4: (15.142, -2.5805e-02, 4.0526e-02, 3.0361e-03, 3.8697e-02, -9.1234e-03, 1.1591e-02, -3.4181e-02),
    5: (0.0, 3.3027e-02, 1.1173e-01, -6.8683e-03, 1.3268e-01, -4.0215e-02, -1.8026e-01, 8.2009e-02),
    6: (-5.2858, -9.0105e-02, 1.5115e-01, -1.2395e-01, -1.7548e-02, 1.7696e-02, 5.9207e-02, -4.4652e-02),
    7: (-5.9867, 2.7426e-02, -3.4435e-03, -1.7448e-02, 4.9939e-03, 0.0, 0.0, 0.0),
    8: (0.0, -1.1447e-01, 4.5532e-02, 3.4212e-02, -1.7567e-02, 0.0, 0.0, 0.0),
    9: (0.0, -1.1414e-01, 3.822e-02, -1.8884e-02, 1.2312e-02, -1.4028e-03, -1.8404e-04, 3.3098e-04),
    10: (-3.606, 7.0614e-03, -1.6017e-02, 2.7713e-02, -2.7616e-02, 1.1097e-02, -4.4386e-04, -4.0409e-04),
    11: (-3.3444, -5.7436e-02, 3.1655e-02, 1.3161e-02, -7.6962e-03, 8.942e-04, 1.0894e-04, -4.3004e-05),
    12: (0.0, -1.0168e-01, 3.1553e-02, -5.0807e-03, 4.6965e-04, -3.0303e-06, -2.2471e-06, -2.7971e-08),
    13: (-6.7453, -6.4833e-02, 1.9992e-02, -4.5777e-03, 5.4703e-04, -1.2495e-05, -4.3864e-06, 3.4938e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11221464B2/embodiment-2")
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
