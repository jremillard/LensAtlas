"""US9448386B2/example-3: camera lens, 7 elements, 10.88 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 10.88 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.3, 2.43, (1.5346, 56.1)),  # 1
    (-311.769, 0.049, None),  # 2: stop
    (15.636, 0.296, (1.6355, 24)),
    (4.847, 0.134, None),
    (8.086, 0.541, (1.5346, 56.1)),  # 5
    (17.887, 1.152, None),
    (-3.268, 0.492, (1.6355, 24)),
    (-3.911, 0.05, None),
    (-10.323, 2.024, (1.6355, 24)),
    (-17.42, 0.409, None),  # 10
    (8.927, 0.646, (1.5346, 56.1)),
    (10.432, 0.7, None),
    (13.148, 0.76, (1.6355, 24)),
    (5.511, 0.44, None),
    (INF, 0.3, (1.5168, 64.2)),  # 15
    (INF, 1.131, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -1.038e-03, 3.43e-04, -8.024e-05, 6.292e-06, 2.127e-07, -5.376e-08, -5.718e-10),
    2: (0.0, 1.842e-02, -1.448e-02, 5.161e-03, -9.132e-04, 5.236e-05, 5.824e-06, -7.112e-07),
    3: (0.0, 1.704e-02, -2.025e-02, 7.416e-03, -1.305e-03, 9.57e-05, 1.656e-06, -4.532e-07),
    4: (0.0, 6.821e-03, -1.205e-02, 3.471e-03, -3.456e-04, 3.834e-06, 1.155e-07, 2.306e-07),
    5: (0.0, 4.042e-03, -4.732e-03, 1.319e-03, -1.148e-04, 1.088e-06, 1.034e-06, -3.437e-08),
    6: (0.0, -4.938e-03, 1.613e-04, 9.595e-04, -3.361e-04, 2.67e-05, 4.836e-06, -1.031e-06),
    7: (0.0, -8.177e-03, 1.125e-03, -9.875e-05, -4.778e-05, -1.854e-05, 1.3e-06, 4.278e-07),
    8: (0.0, -8.574e-03, 1.865e-03, -1.597e-04, -1.638e-05, -3.099e-06, -1.833e-06, 7.218e-07),
    9: (0.0, -7.66e-03, -5.036e-04, -4.274e-06, -2.335e-05, -1.854e-06, 2.96e-07, 3.958e-08),
    10: (0.0, -4.613e-03, -1.808e-04, 6.17e-05, -3.871e-06, 1.859e-07, -1.096e-09, -4.257e-10),
    11: (0.0, -1.11e-02, 4.474e-05, 9.432e-06, 7.902e-07, 1.87e-09, 3.984e-10, -1.193e-10),
    12: (0.0, -7.493e-03, -2.431e-04, 3.817e-05, -1.743e-06, 3.133e-08, 2.16e-10, 5.987e-12),
    13: (0.0, -1.939e-02, 1.379e-03, -3.268e-05, -5.612e-09, 5.547e-09, 7.726e-12, 1.206e-12),
    14: (-16.61, -1.191e-02, 6.454e-04, -1.707e-05, 2.452e-07, 1.012e-08, -6.891e-10, 1.006e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9448386B2/example-3")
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
