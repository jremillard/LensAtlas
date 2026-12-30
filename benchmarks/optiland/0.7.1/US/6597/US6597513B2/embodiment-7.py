"""Zoom lens, 7 elements, 8 to 31 mm, f/2.4 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.4  # no value depends on it

POSITIONS = {  # d6, d12, d14, d16
    1: (22.03, 5.21, 4.62, -0.004988),
    2: (6.56, 16.24, 3.63, -0.028381),
    3: (1.3, 28.87, 2.49, -0.053811),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -0.00019897, -1.1901e-06, 0.0),
    9: (0.0, 0.00015702, 0.0, 0.0),
    13: (0.0, 0.00020655, -3.8057e-06, 8.0815e-09),
    14: (0.0, 0.0003, -5e-06, 0.0),
}  # fmt: skip


def rows(d6, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (22.97, 0.9, 1.883),  # 1
        (9.288, 2.75, None),
        (-37.731, 0.9, 1.834),
        (37.731, 0.96, None),
        (18.441, 2.1, 1.84666),  # 5
        (INF, d6, None),
        (INF, 0.7, None),
        (9.226, 2.82, 1.58913),
        (-23.379, 0.27, None),
        (21.896, 2.95, 1.804),  # 10
        (-9.473, 2.18, 1.6727),
        (5.443, d12, None),
        (59.247, 2.6, 1.58913),
        (-18.257, d14, None),
        (INF, 2.7, 1.51633),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6597513B2/embodiment-7")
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
