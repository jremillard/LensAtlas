"""US9835825B2/example-3: miniature camera lens, 6 elements, 4.59 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.59 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.878, 0.844, (1.5346, 56.1)),  # 1: stop
    (27.232, 0.04, None),
    (-322.058, 0.244, (1.6355, 23.9)),
    (4.026, 0.196, None),
    (3.848, 0.496, (1.5346, 56.1)),  # 5
    (11.128, 0.369, None),
    (-4.345, 0.259, (1.5346, 56.1)),
    (-4.706, 0.343, None),
    (3.96, 0.942, (1.6355, 23.9)),
    (3.466, 0.258, None),  # 10
    (7.574, 0.723, (1.5346, 56.1)),
    (3.354, 0.15, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.503, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -5.636e-03, 1.594e-02, -2.429e-02, 7.62e-03, 4.343e-03, -3.377e-03, -2.417e-04),
    2: (0.0, 1.738e-01, -5.001e-01, 5.794e-01, -3.653e-01, 1.005e-01, 3.971e-03, -6.543e-03),
    3: (0.0, 1.64e-01, -4.846e-01, 6.087e-01, -3.54e-01, 5.146e-02, 3.79e-02, -1.371e-02),
    4: (0.0, 7.228e-03, -9.529e-02, 1.697e-01, -8.571e-02, -7.601e-03, 2.148e-02, -4.303e-03),
    5: (0.0, -4.083e-02, -6.56e-02, 7.09e-02, -7.585e-02, 5.002e-02, -1.496e-02, 3.489e-03),
    6: (0.0, -7.546e-03, -1.3e-02, -2.82e-02, 1.626e-02, -8.742e-04, -1.791e-04, 8.259e-04),
    7: (0.0, -2.078e-02, 3.798e-02, -2.367e-02, 1.008e-03, 1.391e-03, 2.862e-03, -1.263e-03),
    8: (0.0, -1.282e-01, 1.159e-01, -6.221e-02, 2.267e-02, 1.863e-04, -2.416e-03, 3.439e-04),
    9: (0.0, -1.47e-01, 6.265e-02, -3.562e-02, 1.017e-02, 6.489e-04, -1.512e-03, 2.946e-04),
    10: (0.0, -6.468e-02, 4.669e-03, 1.358e-04, -1.441e-04, 1.977e-05, 3.982e-07, -1.417e-07),
    11: (0.0, -8.232e-02, 1.356e-02, -1.084e-04, -1.17e-04, 1.489e-06, 7.682e-07, -2.89e-08),
    12: (0.0, -8.043e-02, 1.531e-02, -1.43e-03, 1.383e-05, 4.768e-06, -3.487e-08, -1.558e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9835825B2/example-3")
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
