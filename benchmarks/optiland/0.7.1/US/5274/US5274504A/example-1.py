"""Zoom lens, 4 elements, 36.2 to 101.51 mm, f/4.1 to 8.8. Optiland 0.7.1.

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

POSITIONS = {  # d2, d5, d9
    1: (9.75, 18.31, 6.020993),
    2: (9.59, 7.87, 32.85219),
    3: (8.76, 2.96, 68.21208),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -4.67e-05, -2.25e-07, -3.93e-09, 0.0),
    4: (0.0, 2.18e-05, -9.52e-08, 0.0, 0.0),
    7: (0.0, -2.73e-05, 1.55e-07, -2.24e-09, -7.24e-12),
}  # fmt: skip


def rows(d2, d5, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (20.72, 1.5, 1.84666),  # 1
        (17.25, d2, None),
        (483.39, 3.0, 1.497),
        (-13.35, 1.0, None),
        (INF, d5, None),  # 5
        (-47.25, 3.0, 1.59551),
        (-22.47, 4.11, None),
        (-15.42, 1.7, 1.7725),
        (949.56, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5274504A/example-1")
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
