"""US9285568B2/example-14: miniature camera lens, 6 elements, 3.907 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 3.907 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.933, 0.496, (1.5305, 55.7)),  # 1: stop
    (4.037, 0.04, None),
    (6.059, 0.854, (1.618, 63.4)),
    (-2.308, 0.04, None),
    (-37.884, 0.2, (1.6504, 21.54)),  # 5
    (2.281, 0.401, None),
    (-3.273, 0.246, (1.5305, 55.7)),
    (-6.095, 0.04, None),
    (3.173, 0.4, (1.6504, 21.54)),
    (10.723, 0.841, None),  # 10
    (2.388, 0.4, (1.5305, 55.7)),
    (1.104, 0.202, None),
    (INF, 0.11, (1.5168, 64.2)),
    (INF, 0.407, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-3.20029, 1.58284e-02, -4.55082e-02, -1.41464e-03, -1.04681e-02, 0.0),
    2: (-7.3319, -2.79061e-03, -6.9749e-02, 1.96141e-02, -1.2513e-02, 0.0),
    3: (-30.0, 5.54474e-02, -2.43944e-02, 3.34878e-02, -1.87054e-02, 0.0),
    4: (-27.7788, -3.70267e-02, 2.55298e-02, -1.38507e-03, -2.25657e-02, 8.72465e-03),
    5: (-30.0, -6.68899e-02, -1.30094e-02, 3.14038e-02, -1.34841e-02, 7.16342e-03),
    6: (-28.1978, -1.72864e-02, -2.18177e-02, 3.80281e-02, -1.24714e-02, 1.92574e-02),
    7: (-18.8497, 1.4037e-02, -2.57491e-03, -2.68141e-02, 1.96981e-02, -1.59034e-03),
    8: (5.26896, 2.77977e-03, 4.2962e-02, -4.22532e-03, 7.29221e-04, -1.61833e-03),
    9: (-13.2549, -3.40847e-02, 1.98618e-02, -7.38145e-03, 2.39789e-03, -6.22482e-04),
    10: (5.13341, -1.33327e-02, -7.97577e-03, 8.02368e-03, -2.20548e-03, 7.68641e-05),
    11: (-30.0, -2.24658e-01, 4.97811e-02, 3.69136e-03, -3.5221e-03, 4.61947e-04),
    12: (-6.89318, -1.00075e-01, 3.0787e-02, -7.46879e-03, 1.13968e-03, -8.97919e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9285568B2/example-14")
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
lens.wavelengths.add(WAVELENGTH, is_primary=True)


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
