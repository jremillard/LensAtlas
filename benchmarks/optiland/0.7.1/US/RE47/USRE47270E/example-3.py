"""USRE47270E/example-3: miniature camera lens, 5 elements, 3.75 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.75 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.469, 0.529, (1.5346, 56)),  # 1: stop
    (17.604, 0.057, None),
    (5.107, 0.311, (1.6142, 25.6)),
    (1.967, 0.416, None),
    (17.45, 0.397, (1.5346, 56)),  # 5
    (-30.875, 0.475, None),
    (-4.948, 0.355, (1.5346, 56)),
    (-5.213, 0.1, None),
    (1.293, 0.6, (1.5346, 56)),
    (1.078, 0.23, None),  # 10
    (INF, 0.3, (1.5163, 64.1)),
    (INF, 0.679, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -8.828e-03, -3.6e-02, 9.073e-02, -1.009e-01, 0.0, 0.0, 0.0),
    2: (0.0, -3.033e-01, 7.653e-01, -9.313e-01, 4.154e-01, 0.0, 0.0, 0.0),
    3: (0.0, -3.902e-01, 1.046e+00, -1.308e+00, 6.546e-01, 0.0, 0.0, 0.0),
    4: (0.0, -1.685e-01, 5.385e-01, -6.571e-01, 3.751e-01, 0.0, 0.0, 0.0),
    5: (0.0, -2.018e-01, 1.608e-01, -1.86e-01, 1.964e-01, -4.17e-02, -8.252e-02, 7.45e-02),
    6: (0.0, -1.444e-01, 7.709e-02, -2.736e-01, 5.001e-01, -4.125e-01, 1.604e-01, -1.293e-02),
    7: (0.0, 3.633e-01, -4.604e-01, 3.078e-01, -1.143e-01, -4.492e-03, 1.475e-02, -2.511e-03),
    8: (0.0, 8.745e-02, 3.309e-02, -7.145e-02, 3.112e-02, -7.667e-03, 1.606e-03, -2.108e-04),
    9: (-1.169, -4.523e-01, 2.282e-01, -5.435e-02, 2.186e-03, 1.437e-03, -1.637e-04, -1.044e-05),
    10: (-3.124, -2.106e-01, 1.146e-01, -4.588e-02, 1.135e-02, -1.663e-03, 1.403e-04, -6.224e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("USRE47270E/example-3")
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
