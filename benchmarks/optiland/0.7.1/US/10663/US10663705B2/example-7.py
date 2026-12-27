"""US10663705B2/example-7: camera lens, 12 elements, 16.66 mm, f/1.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 16.66 / 1.46

ROWS = [  # radius, thickness, (index, Abbe number)
    (55.0, 1.5, (1.51633, 64.14)),  # 1
    (16.125, 6.97, None),
    (29.591, 4.37, (1.84666, 23.78)),
    (103.166, 1.2, (1.437, 95)),
    (19.711, 15.57, None),  # 5
    (-16.595, 4.1, (1.59551, 39.24)),
    (37.147, 6.02, (1.618, 63.33)),
    (-57.498, 1.1, None),
    (INF, 1.4, None),  # 9: stop
    (41.78, 4.79, (1.80139, 45.46)),  # 10
    (-54.286, 0.2, None),
    (164.256, 1.5, (1.85478, 24.8)),
    (83.954, 4.44, (1.497, 81.61)),
    (-35.424, 0.73, None),
    (71.58, 1.2, (1.85478, 24.8)),  # 15
    (23.525, 6.27, None),
    (28.159, 5.5, (1.79952, 42.22)),
    (1984.563, 2.6, None),
    (43.251, 1.2, (1.84666, 23.78)),
    (26.498, 5.57, None),  # 20
    (81.401, 3.13, (1.85135, 40.1)),
    (-97.149, 15.78, None),
    (INF, 4.0, (1.51633, 64.14)),
    (INF, 0.8, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -5.11598e-08, 1.3622e-09, 0.0, 0.0),
    2: (-0.61, 4.85768e-06, 1.05229e-08, 0.0, 0.0),
    10: (0.0, -3.02186e-06, 9.47984e-09, -1.70103e-12, 0.0),
    11: (0.0, 1.40851e-05, 4.65529e-09, 7.42704e-12, 0.0),
    22: (0.0, 6.29976e-06, -4.34187e-09, 9.6135e-11, -6.34737e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10663705B2/example-7")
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
