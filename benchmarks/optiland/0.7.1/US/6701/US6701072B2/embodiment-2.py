"""Zoom lens, 7 elements, 28.96 to 100.33 mm, f/4.7 to 12.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (4.45, 10.31, 6.604359),
    2: (10.22, 5.11, 24.3425),
    3: (16.94, 1.76, 50.71795),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -0.00012744, -9.8834e-07, 3.611e-08, -6.2108e-10),
    12: (0.0, 7.7228e-05, 7.3331e-07, -7.4042e-09, 5.1027e-11),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-29.0482, 2.1001, 1.84666),  # 1
        (-51.3356, 0.3098, None),
        (26.3085, 2.7899, 1.51633),
        (-59.0919, d4, None),
        (INF, 1.3, None),  # 5
        (-11.4998, 2.7278, 1.7432),
        (-151.6003, 0.1041, None),
        (26.0792, 2.8927, 1.51742),
        (-18.7805, 0.2668, None),
        (-248.2211, 2.9286, 1.58313),  # 10
        (-13.4032, d11, None),
        (-23.644, 2.5, 1.52542),
        (-22.5766, 2.9367, None),
        (-11.7428, 1.6, 1.79952),
        (-151.5947, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6701072B2/embodiment-2")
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
