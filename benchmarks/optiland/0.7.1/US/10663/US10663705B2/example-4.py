"""US10663705B2/example-4: camera lens, 12 elements, 16.66 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 16.66 / 1.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (55.0, 1.5, (1.51633, 64.14)),  # 1
    (15.002, 7.0, None),
    (48.913, 6.0, (1.85478, 24.8)),
    (-73.957, 3.82, (1.437, 95)),
    (17.004, 9.3, None),  # 5
    (-17.053, 1.2, (1.59551, 39.24)),
    (30.955, 5.62, (1.618, 63.33)),
    (-38.217, 1.1, None),
    (INF, 1.4, None),  # 9: stop
    (42.692, 5.92, (1.7432, 49.34)),  # 10
    (-34.094, 0.2, None),
    (39.953, 5.56, (1.437, 95)),
    (-51.816, 1.67, None),
    (619.837, 1.2, (1.85478, 24.8)),
    (21.56, 8.95, None),  # 15
    (33.102, 5.5, (1.79952, 42.22)),
    (-386.731, 3.54, None),
    (-178.902, 3.0, (1.88202, 37.22)),
    (-52.267, 0.73, None),
    (45.046, 2.0, (1.84666, 23.78)),  # 20
    (20.259, 3.66, None),
    (35.0, 6.0, (1.88202, 37.22)),
    (-417.07, 10.26, None),
    (INF, 4.0, (1.51633, 64.14)),
    (INF, 0.8, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6
    2: (-0.331, 2.01299e-06, 1.26419e-09),
    10: (0.0, -5.11114e-06, -4.28164e-09),
    11: (0.0, 9.60803e-06, -5.34232e-09),
    18: (0.0, -1.63529e-05, 1.23564e-08),
    22: (0.0, 1.25657e-05, 1.00542e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10663705B2/example-4")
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
