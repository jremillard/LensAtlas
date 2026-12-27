"""US8508855B2/table-7: camera lens, 6 elements, 1 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 71.968
STOP = 1  # not given in the patent
EPD = 1 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-0.395, 0.086, (1.5101, 56.2)),  # 1: stop
    (0.692, 0.061, None),
    (0.719, 0.215, (1.7725, 49.6)),
    (-1.586, 0.014, None),
    (0.393, 0.235, (1.6935, 53.2)),  # 5
    (1.255, 0.097, None),
    (-1.02, 0.054, (1.8467, 23.8)),
    (0.704, 0.046, None),
    (3.212, 0.158, (1.713, 53.9)),
    (-0.751, 0.108, None),  # 10
    (INF, 0.806, (1.5163, 64.1)),
    (INF, 0.072, None),
    (1.176, 0.18, (1.8061, 40.9)),
    (INF, 0.062, None),
    (INF, 0.108, (1.5163, 64.1)),  # 15
    (INF, 0.004043, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A10
    1: (0.0, 4.06983e+00, 1.62605e+01, -7.52623e+01, 1.582e+02, 9.38801e+01, -1.57833e+03, 3.12054e+03),
    2: (0.0, -3.96289e+00, 1.39482e+01, 1.30803e+01, -6.85039e+01, -8.43208e+01, -2.99084e+01, 8.15941e+02),
    5: (0.0, -2.411e+00, 0.0, 2.57974e+00, 0.0, 5.16956e+01, 0.0, -6.40602e+02),
    6: (0.0, 2.23771e+00, 0.0, 2.21007e+00, 0.0, 1.24166e+02, 0.0, 5.80033e+02),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8508855B2/table-7")
lens.surfaces.add(index=0, thickness=OBJECT_DISTANCE)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
