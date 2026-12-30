"""Zoom lens, 6 elements, 8 to 22.2 mm, f/2.7 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.4  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (18.85, 6.25, 4.77, 0.01632),
    2: (8.5, 12.68, 4.13, 0.019917),
    3: (2.56, 21.95, 3.2, 0.035292),
}

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 0.00010127, -7.7813e-08),
    6: (0.0, -0.00023242, -1.6565e-06),
    7: (0.0, 0.00015153, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (1863.387, 1.0, 1.6935),  # 1
        (8.149, 3.9, None),
        (13.31, 1.74, 1.84666),
        (22.638, d4, None),
        (INF, 1.0, None),  # 5
        (7.991, 2.89, 1.58913),
        (-22.555, 0.1, None),
        (12.731, 2.3, 1.804),
        (-95.755, 1.0, 1.74077),
        (5.115, d10, None),  # 10
        (29.496, 2.0, 1.6935),
        (-43.754, d12, None),
        (INF, 2.7, 1.51633),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6597513B2/embodiment-6")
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
