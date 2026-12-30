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
    1: (7.65, 12.484298),
    2: (5.17, 21.216743),
    3: (1.96, 43.208032),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.000153755, 1.21626e-06, 2.30336e-08, -3.18818e-15),
    10: (0.0, 7.59815e-05, 3.10235e-07, 7.51687e-09, -1.01328e-11),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (13.792, 2.3, 1.51633),  # 1
        (53.872, 0.7, None),
        (-26.228, 1.0, 1.834),
        (41.932, 0.75, None),
        (-37.461, 2.0, 1.688931),  # 5
        (-36.83, 1.53, None),
        (28.041, 3.9, 1.51633),
        (-11.327, 0.6, None),
        (INF, d9, None),
        (-37.656, 2.51, 1.73077),  # 10
        (-23.953, 4.13, None),
        (-8.822, 1.2, 1.712995),
        (-46.093, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6384986B1/example-3")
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
