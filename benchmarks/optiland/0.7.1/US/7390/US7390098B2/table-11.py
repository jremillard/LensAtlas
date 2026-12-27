"""US7390098B2/table-11: camera lens, 11 elements, 7.098 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 7.098 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (403.546, 3.7, (1.49015, 57.2)),  # 1: stop
    (36.117, 16.389, None),
    (-193.196, 2.0, (1.713, 53.9)),
    (20.074, 40.0, None),
    (INF, 25.0, None),  # 5
    (58.596, 3.1, (1.80517, 25.5)),
    (-657.064, 0.3, None),
    (31.487, 1.7, (1.713, 53.9)),
    (20.668, 10.041, None),
    (22.355, 2.5, (1.62004, 36.3)),  # 10
    (46.72, 6.5, None),
    (INF, 8.346, None),
    (-66.952, 1.5, (1.834, 33.3)),
    (25.832, 5.0, (1.48749, 70.4)),
    (-42.734, 0.3, None),  # 15
    (96.259, 1.5, (1.80517, 25.5)),
    (24.575, 6.0, (1.5168, 64.2)),
    (-62.896, 0.3, None),
    (34.931, 6.0, (1.497, 81.6)),
    (-52.426, 25.0, None),  # 20
    (65.0, 3.8, (1.834, 33.3)),
    (INF, 10.485, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.47367e-05, -9.66061e-09, 3.50758e-12, 1.01123e-15),
    2: (-7.95748, 2.47708e-05, -1.08407e-08, -1.84706e-11, 9.07824e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7390098B2/table-11")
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
