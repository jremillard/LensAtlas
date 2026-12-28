"""US11314044B2/embodiment-3: wide-angle lens, 6 elements, 3.184 mm, f/2.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.184 / 2.03
HALF_FIELD = 45.42

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.03, None),  # 1: stop
    (6.408, 0.279, (1.5445, 55.99)),
    (9.144, 0.034, None),
    (2.106, 0.522, (1.5445, 55.99)),
    (-10.406, 0.169, None),  # 5
    (30.235, 0.216, (1.6613, 20.37)),
    (4.351, 0.331, None),
    (-3.248, 0.399, (1.5352, 56.09)),
    (-1.932, 0.129, None),
    (-0.78, 0.295, (1.6713, 19.24)),  # 10
    (-1.11, 0.03, None),
    (1.018, 0.854, (1.5352, 56.09)),
    (1.025, 1.031, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-12.642, -1.4063e-01, -5.5308e-02, 8.1417e-02, 1.2996e-01, -8.8597e-01, 1.4696e+00, -8.2012e-01),
    3: (-131.24, -2.9654e-01, 2.2757e-01, -1.7108e-01, -4.7036e-02, 3.3895e-01, -4.4597e-01, 2.0719e-01),
    4: (-8.0008, -2.1237e-02, 1.2021e-01, -1.2646e-01, -9.9472e-02, 1.0918e-02, 6.7237e-02, -8.6007e-02),
    5: (33.147, -1.829e-02, -1.0389e-01, -1.9177e-01, 1.7413e-01, 1.0717e-02, -4.6448e-03, -4.0236e-02),
    6: (145.09, -1.3682e-01, -1.3267e-01, -6.3087e-02, 2.3162e-01, 1.7829e-01, -6.9756e-02, -1.0032e-01),
    7: (2.7553, -5.3566e-02, -7.4142e-02, 2.2245e-02, 8.351e-02, 1.7696e-02, -4.4719e-02, 2.7357e-02),
    8: (-1.5152, -1.2076e-01, 3.0872e-02, 1.2118e-02, -4.6404e-02, -2.6928e-02, 8.0599e-02, -1.0293e-03),
    9: (1.5323, -1.0737e-01, 5.7475e-02, 2.689e-02, 1.0766e-02, 1.3236e-02, 5.6167e-03, -3.2856e-03),
    10: (-5.8648, -2.9311e-03, 4.7022e-03, 9.3057e-03, -1.7884e-03, -5.3356e-03, -1.812e-03, 9.8925e-04),
    11: (-3.7003, 4.5365e-02, -1.6724e-02, -1.4904e-03, 3.1169e-04, 1.6387e-04, 2.9909e-05, -5.1681e-05),
    12: (-6.7235, -7.2767e-02, 1.1013e-02, 1.2577e-04, -4.5119e-05, -5.4323e-06, -2.0622e-06, 3.2304e-07),
    13: (-4.3094, -3.9254e-02, 7.0198e-03, -9.4416e-04, 5.2426e-05, -5.36e-07, -7.7762e-08, 7.85e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11314044B2/embodiment-3")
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
