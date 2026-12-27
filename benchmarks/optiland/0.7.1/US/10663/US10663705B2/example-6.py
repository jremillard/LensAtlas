"""US10663705B2/example-6: camera lens, 13 elements, 16.66 mm, f/1.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 16.66 / 1.42

ROWS = [  # radius, thickness, (index, Abbe number)
    (55.0, 1.5, (1.51633, 64.14)),  # 1
    (15.866, 6.97, None),
    (28.845, 4.31, (1.84666, 23.78)),
    (107.478, 1.2, (1.437, 95)),
    (18.949, 14.69, None),  # 5
    (-18.993, 3.0, (1.48749, 70.23)),
    (-21.079, 3.58, (1.59551, 39.24)),
    (25.0, 4.98, (1.618, 63.33)),
    (-108.625, 1.1, None),
    (INF, 1.4, None),  # 10: stop
    (34.431, 5.13, (1.7432, 49.34)),
    (-58.517, 0.2, None),
    (120.039, 5.09, (1.437, 95)),
    (-34.477, 0.4, None),
    (60.59, 1.2, (1.85478, 24.8)),  # 15
    (21.916, 3.0, (1.72916, 54.68)),
    (21.005, 6.28, None),
    (26.689, 5.5, (1.79952, 42.22)),
    (832.96, 2.6, None),
    (42.13, 1.2, (1.84666, 23.78)),  # 20
    (26.461, 3.62, None),
    (149.304, 2.95, (1.85135, 40.1)),
    (-67.374, 15.24, None),
    (INF, 4.0, (1.51633, 64.14)),
    (INF, 0.8, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.50334e-06, 2.70556e-11, 0.0, 0.0),
    2: (-0.411, 1.28017e-06, 4.80963e-09, 0.0, 0.0),
    11: (0.0, -4.87988e-06, 1.17476e-08, -6.75147e-12, 0.0),
    12: (0.0, 1.59393e-05, 8.2811e-09, 2.14937e-12, 0.0),
    23: (0.0, 8.94284e-06, -9.84673e-09, 1.433e-10, -1.25485e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10663705B2/example-6")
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
