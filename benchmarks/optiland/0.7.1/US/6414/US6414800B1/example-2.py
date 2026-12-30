"""Zoom lens for video cameras, 12 elements, 1 to 22.55 mm, f/1.85 to 3.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d21, d26
    1: (0.18, 6.25, 2.79, 0.4829678),
    2: (4.78, 1.65, 1.17, 2.092356),
    3: (6.08, 0.35, 3.07, 0.1420049),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (2.64239, 0.00673912, 0.000262124, 0.00371477, 0.0),
    15: (-3.31127, 0.0218668, -0.00138403, -0.00175691, 0.00128774),
    16: (40.0, 0.00594845, -0.000105613, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d21, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (12.297, 0.38, 1.84666),  # 1
        (6.682, 1.52, 1.603112),
        (-120.232, 0.05, None),
        (6.114, 0.88, 1.696797),
        (16.311, d5, None),  # 5
        (12.864, 0.2, 1.834),
        (1.344, 0.74, None),
        (-3.873, 0.2, 1.81474),
        (-75.0, 0.07, None),
        (2.319, 0.7, 1.84666),  # 10
        (-3.711, 0.04, None),
        (-3.139, 0.17, 1.806098),
        (3.131, d13, None),
        (INF, 0.38, None),
        (2.489, 0.85, 1.583126),  # 15
        (25.305, 0.1, None),
        (5.216, 0.2, 1.84666),
        (2.738, 0.33, None),
        (12.789, 0.55, 1.51633),
        (-4.292, 0.5, None),  # 20
        (INF, d21, None),
        (3.06, 0.7, 1.51633),
        (-2.829, 0.17, 1.84666),
        (-5.411, 0.75, None),
        (INF, 0.82, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6414800B1/example-2")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
