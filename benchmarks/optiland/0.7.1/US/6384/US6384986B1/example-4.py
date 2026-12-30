"""Zoom lens, 6 elements, 36 to 70 mm, f/4.6 to 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (8.48, 12.502024),
    2: (5.6, 21.866069),
    3: (1.96, 44.875032),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.000142641, 9.62281e-07, 2.24512e-08, 0.0),
    10: (0.0, 6.49244e-05, -2.66451e-07, 1.60957e-08, -1.12373e-10),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (13.63, 2.0, 1.51633),  # 1
        (42.766, 0.86, None),
        (-25.802, 1.0, 1.834),
        (35.747, 0.86, None),
        (-39.287, 1.7, 1.73077),  # 5
        (-32.58, 1.6, None),
        (28.869, 4.0, 1.51633),
        (-11.409, 0.6, None),
        (INF, d9, None),
        (-36.939, 2.5, 1.73077),  # 10
        (-23.173, 4.35, None),
        (-9.581, 1.2, 1.712995),
        (-54.9, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6384986B1/example-4")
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
