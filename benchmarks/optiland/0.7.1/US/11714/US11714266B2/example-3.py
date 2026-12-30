"""Dot projector lens, 3 lenses, 4.5 mm, NA 0.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.43734, -1.7212, 9.6981, -33.003, 59.778, -51.63, 15.061),
    2: (-0.022, 0.47602, -1.945, 21.787, -140.74, 454.95, -747.3, 505.04),
    3: (-4.3304, 1.1546, -7.6304, 43.724, -460.64, 3001.4, -10016.0, 13697.0),
    4: (0.0, 1.892, 0.3519, -59.719, 515.82, -2030.9, 3835.6, -2800.7),
    5: (1.0143, -0.035628, 0.25174, -3.5535, 20.147, -61.586, 94.448, -58.285),
    6: (-0.5063, -0.028717, -0.0075826, -0.045109, 0.087442, -0.12221, 0.082861, -0.026448),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.0933, 0.6217, 1.63),  # 1
    (-3.8958, 0.3413, None),
    (-1.0038, 0.28, 1.63),
    (1.4374, 0.8878, None),
    (-1.7029, 1.0992, 1.79),  # 5
    (-1.1984, -0.2, None),
    (INF, 700.0, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11714266B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
