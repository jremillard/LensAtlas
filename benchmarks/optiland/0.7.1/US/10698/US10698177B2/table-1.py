"""US10698177B2/table-1: camera lens, 5 elements, 11 mm, f/2.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 11 / 2.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.013, None),  # 1: stop
    (2.391, 1.361, (1.515, 56.96)),
    (7.069, 0.05, None),
    (4.779, 0.625, (1.515, 56.96)),
    (-52.173, 0.05, None),  # 5
    (-20.272, 0.262, (1.64, 23.53)),
    (4.707, 1.966, None),
    (-2.894, 0.342, (1.544, 55.95)),
    (-20.141, 0.661, None),
    (17.468, 0.633, (1.64, 23.53)),  # 10
    (-169.172, 0.05, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 2.79, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0136, -2.05e-03, -9.63e-05, -6.15e-05, 0.0, 0.0, 0.0),
    3: (0.0, 2.83e-03, -5.11e-03, 1.12e-03, 0.0, 0.0, 0.0),
    4: (1.59, 7.31e-03, -8.97e-03, 7.07e-04, 0.0, 0.0, 0.0),
    5: (0.0, -1.36e-03, -5.51e-03, 7.25e-04, 0.0, 0.0, 0.0),
    6: (0.0, 1.88e-02, -3.86e-03, -8.51e-04, 4.34e-04, 0.0, 0.0),
    7: (8.31, 2.93e-02, -5.13e-04, -3.53e-03, 5.93e-04, 0.0, 0.0),
    8: (0.0, 8.69e-02, -5.99e-02, 1.38e-02, -5.17e-03, 8.14e-04, 0.0),
    9: (0.0, 9.79e-02, -3.02e-02, -4.79e-03, 3.26e-03, -4.13e-04, 0.0),
    10: (0.0, -1.4e-02, 1.28e-02, -1.24e-03, -5.24e-04, 1.54e-04, -1.3e-05),
    11: (0.0, -2.69e-02, 1.07e-02, -2.79e-03, 9.67e-04, -1.71e-04, 9.89e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10698177B2/table-1")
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
