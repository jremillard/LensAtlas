"""US10663705B2/example-2: camera lens, 13 elements, 12.24 mm, f/1.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 12.24 / 1.29

ROWS = [  # radius, thickness, (index, Abbe number)
    (65.851, 1.5, (1.48749, 70.23)),  # 1
    (20.176, 4.5, None),
    (22.73, 1.5, (1.497, 81.61)),
    (13.136, 4.0, None),
    (23.624, 5.1, (1.85478, 24.8)),  # 5
    (57.035, 1.21, (1.437, 95)),
    (17.122, 18.0, None),
    (-17.661, 1.2, (1.65412, 39.68)),
    (22.589, 1.0, (1.63387, 23.37)),
    (26.594, 4.54, (1.603, 65.44)),  # 10
    (-89.737, 1.1, None),
    (INF, 1.5, None),  # 12: stop
    (35.46, 5.66, (1.7432, 49.34)),
    (-31.356, 0.2, None),
    (49.448, 6.38, (1.437, 95)),  # 15
    (-29.19, 0.94, None),
    (507.132, 1.2, (1.85478, 24.8)),
    (23.2, 4.84, None),
    (31.139, 5.5, (1.79952, 42.22)),
    (-91.759, 2.67, None),  # 20
    (54.909, 2.41, (1.91082, 35.25)),
    (29.219, 2.95, None),
    (63.079, 3.68, (1.7432, 49.34)),
    (-74.437, 11.55, None),
    (INF, 4.0, (1.51633, 64.14)),  # 25
    (INF, 0.8, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -9.78455e-06, -1.2858e-08, 0.0),
    4: (-0.993, 1.16198e-05, -2.84717e-08, 0.0),
    13: (0.0, -1.50718e-05, 2.77101e-08, 0.0),
    14: (0.0, 2.14724e-05, 3.69792e-09, 8.79712e-11),
    23: (0.0, 2.53647e-05, 9.99169e-08, -1.35395e-10),
    24: (0.0, 4.50034e-05, 1.14644e-07, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10663705B2/example-2")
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
