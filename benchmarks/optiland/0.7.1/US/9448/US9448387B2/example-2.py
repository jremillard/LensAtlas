"""US9448387B2/example-2: miniature camera lens, 6 elements, 4.41 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 4.41 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.777, 0.614, (1.5346, 56.1)),  # 1
    (-4.101, 0.109, None),  # 2: stop
    (-4.097, 0.608, (1.5346, 56.1)),
    (-2.28, 0.059, None),
    (-10.179, 0.269, (1.6355, 24)),  # 5
    (3.839, 0.605, None),
    (-2.637, 0.6, (1.6142, 26)),
    (-2.032, 0.068, None),
    (2.867, 0.683, (1.5346, 56.1)),
    (2.495, 0.447, None),  # 10
    (-20.73, 0.404, (1.5346, 56.1)),
    (3.32, 0.1, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.631, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -4.774e-02, -5.967e-03, -4.342e-02, 2.143e-02, 1.02e-02, -2.197e-02, 9.79e-03),
    2: (0.0, -2.032e-02, 2.834e-03, -2.865e-02, 1.925e-02, 2.745e-02, -5.163e-02, 2.546e-02),
    3: (0.0, 4.925e-02, -1.824e-02, 2.665e-02, -5.057e-02, 2.26e-02, -5.001e-03, 3.403e-03),
    4: (0.0, -2.168e-02, -2.133e-02, 2.034e-03, 3.01e-04, -6.787e-04, 1.226e-03, -6.058e-04),
    5: (0.0, -1.521e-01, 4.348e-02, 2.402e-02, -4.407e-06, 1.329e-02, -1.46e-02, 3.374e-03),
    6: (0.0, -8.509e-02, 4.221e-02, 2.434e-03, 3.01e-03, -6.542e-03, 6.412e-03, -1.976e-03),
    7: (0.0, 1.27e-01, -1.213e-01, 8.665e-02, -5.967e-02, 8.844e-03, 5.705e-03, -1.522e-03),
    8: (0.0, 2.921e-02, 1.518e-02, -1.487e-02, 1.128e-03, -1.116e-03, 2.385e-04, 2.474e-04),
    9: (0.0, -1.551e-01, 5.179e-02, -1.993e-02, 2.061e-03, -3.48e-04, 1.802e-04, -2.742e-06),
    10: (0.0, -1.238e-01, 2.829e-02, -8.372e-03, 8.973e-04, 2.093e-04, -5.173e-05, 2.629e-06),
    11: (0.0, -8.76e-02, 1.537e-02, 2.183e-04, 2.367e-05, -5.823e-05, 6.483e-06, -1.607e-07),
    12: (0.0, -9.78e-02, 2.51e-02, -3.643e-03, 1.965e-04, 8.839e-06, -1.712e-06, 6.852e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9448387B2/example-2")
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
