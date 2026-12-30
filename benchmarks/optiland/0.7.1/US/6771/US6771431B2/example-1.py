"""Zoom lens, 9 elements, 1 to 2.87 mm, f/2.87 to 4.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d14, d17, d19
    1: (3.54, 0.74, 0.5, 0.187692),
    2: (0.93, 1.84, 0.61, 0.180153),
    3: (0.31, 2.64, 0.69, 0.178051),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.843033, 0.0194116, -0.00381432, 0.100799, -0.181189),
}  # fmt: skip


def rows(d8, d14, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (8.517, 0.41, 1.712995),  # 1
        (-48.127, 0.07, None),
        (7.281, 0.15, 1.834),
        (1.733, 0.47, None),
        (44.462, 0.15, 1.531717),  # 5
        (1.527, 0.38, None),
        (1.959, 0.33, 1.84666),
        (3.985, d8, None),
        (4.079, 0.29, 1.7433),
        (-4.16, 0.09, None),  # 10
        (INF, 0.09, None),
        (0.937, 0.4, 1.712995),
        (-2.335, 0.1, 1.6727),
        (0.654, d14, None),
        (3.035, 0.36, 1.517417),  # 15
        (-1.479, 0.09, 1.84666),
        (-2.372, d17, None),
        (INF, 0.36, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6771431B2/example-1")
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
