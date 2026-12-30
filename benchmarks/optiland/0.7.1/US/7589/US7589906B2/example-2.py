"""Zoom lens, 7 elements, 7.9 to 22.8 mm, f/2.88 to 5.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.39  # no value depends on it

POSITIONS = {  # d4, d10, d13, d15
    1: (16.01, 5.77, 1.64, 1.493448),
    2: (2.72, 5.96, 8.88, 1.506666),
    3: (1.42, 6.0, 10.94, 1.473999),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.68398, 0.00126038, -2.08003e-05, 4.46814e-07, -4.86921e-09),
    6: (-2.42518, -0.000105442, -4.69148e-06, -4.69208e-07, 9.88667e-09),
    11: (0.0, -0.000366437, -0.000118989, 1.5797e-05, -1.05192e-06),
}  # fmt: skip


def rows(d4, d10, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (94.602, 1.6, 1.882997),  # 1
        (5.999, 1.45, None),
        (9.486, 2.0, 1.805181),
        (37.373, d4, None),
        (INF, 0.8, None),  # 5
        (10.658, 1.82, 1.80238),
        (-28.466, 1.51, 1.84666),
        (13.869, 0.69, None),
        (8.936, 2.35, 1.48749),
        (-8.791, d10, None),  # 10
        (-6.441, 2.0, 1.68378),
        (-4.141, 0.9, 1.882997),
        (-13.262, d13, None),
        (INF, 2.5, 1.51633),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7589906B2/example-2")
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
