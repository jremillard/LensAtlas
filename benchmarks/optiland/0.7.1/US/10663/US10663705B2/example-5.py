"""US10663705B2/example-5: camera lens, 11 elements, 16.66 mm, f/1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 16.66 / 1.43

ROWS = [  # radius, thickness, (index, Abbe number)
    (55.0, 1.5, (1.51633, 64.14)),  # 1
    (16.152, 6.97, None),
    (29.296, 4.07, (1.84666, 23.78)),
    (101.854, 1.2, (1.437, 95)),
    (19.616, 15.89, None),  # 5
    (-17.432, 4.87, (1.59551, 39.24)),
    (25.0, 5.57, (1.618, 63.33)),
    (-92.125, 1.1, None),
    (INF, 1.4, None),  # 9: stop
    (37.422, 5.35, (1.7432, 49.34)),  # 10
    (-48.463, 0.2, None),
    (97.641, 5.22, (1.437, 95)),
    (-36.29, 1.06, None),
    (67.175, 1.2, (1.85478, 24.8)),
    (22.469, 6.38, None),  # 15
    (27.99, 5.5, (1.79952, 42.22)),
    (1083.136, 2.64, None),
    (42.272, 1.2, (1.84666, 23.78)),
    (26.765, 4.83, None),
    (108.668, 2.99, (1.85135, 40.1)),  # 20
    (-83.062, 16.0, None),
    (INF, 4.0, (1.51633, 64.14)),
    (INF, 0.8, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.05263e-07, 1.50467e-09, 0.0, 0.0),
    2: (-0.478, 1.44855e-06, 4.07338e-09, 0.0, 0.0),
    10: (0.0, -6.18215e-06, 1.05767e-08, -1.01733e-12, 0.0),
    11: (0.0, 1.41829e-05, 4.00552e-09, 1.28494e-11, 0.0),
    21: (0.0, 6.95815e-06, -7.2739e-09, 1.20429e-10, -1.47139e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10663705B2/example-5")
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
