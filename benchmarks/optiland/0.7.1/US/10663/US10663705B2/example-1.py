"""US10663705B2/example-1: wide-angle lens, 12 elements, 11.81 mm, f/1.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 11.81 / 1.28

ROWS = [  # radius, thickness, (index, Abbe number)
    (68.633, 1.5, (1.48749, 70.23)),  # 1
    (20.456, 5.09, None),
    (25.251, 1.5, (1.497, 81.61)),
    (13.822, 4.0, None),
    (28.857, 5.26, (1.85478, 24.8)),  # 5
    (124.136, 1.2, (1.437, 95)),
    (17.0, 18.34, None),
    (-16.803, 1.2, (1.60562, 43.7)),
    (28.758, 4.83, (1.603, 65.44)),
    (-50.74, 1.1, None),  # 10
    (INF, 1.5, None),  # 11: stop
    (41.636, 5.17, (1.7432, 49.34)),
    (-32.375, 0.2, None),
    (47.229, 5.98, (1.437, 95)),
    (-30.189, 0.61, None),  # 15
    (11751.918, 1.2, (1.85478, 24.8)),
    (24.912, 4.86, None),
    (33.059, 5.5, (1.79952, 42.22)),
    (-87.841, 2.74, None),
    (57.438, 2.5, (1.91082, 35.25)),  # 20
    (27.174, 3.36, None),
    (88.944, 3.85, (1.7432, 49.34)),
    (-42.968, 11.68, None),
    (INF, 4.0, (1.51633, 64.14)),
    (INF, 0.8, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -1.29223e-05, -9.69874e-09, 0.0),
    4: (-1.465, 2.42723e-05, -6.4453e-08, 0.0),
    12: (0.0, -1.11398e-05, 2.53854e-08, 0.0),
    13: (0.0, 2.02171e-05, 7.7679e-09, 7.28212e-11),
    22: (0.0, -5.66065e-06, -7.20694e-08, -1.81582e-10),
    23: (0.0, 1.43073e-05, -9.1537e-08, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10663705B2/example-1")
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
