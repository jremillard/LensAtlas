"""Zoom lens, 9 elements, 5.4 to 16 mm, f/2.5 to 4.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.27  # no value depends on it

POSITIONS = {  # d8, d16, d20
    1: (20.272, 2.007, 0.000141),
    2: (6.56, 6.798, 0.000566),
    3: (2.104, 11.412, 0.000398),
}

ASPHERES = {  # surface: K, A4, A6
    15: (0.0, -0.000838, -5.35e-05),
    17: (0.0, 2.82e-05, 1.93e-06),
}  # fmt: skip


def rows(d8, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (32.915, 2.9, 1.6228),  # 1
        (-257.587, 0.2, None),
        (42.395, 1.0, 1.83481),
        (10.364, 2.28, None),
        (INF, 1.0, 1.804),  # 5
        (9.037, 1.88, None),
        (11.861, 2.08, 1.80518),
        (44.717, d8, None),
        (INF, 0.7, None),
        (11.942, 1.38, 1.6968),  # 10
        (710.645, 0.32, None),
        (6.241, 2.03, 1.58913),
        (39.815, 2.5, 1.80518),
        (5.208, 0.73, None),
        (14.574, 1.71, 1.58913),  # 15
        (-182.342, d16, None),
        (30.371, 2.1, 1.58913),
        (-73.259, 3.738, None),
        (INF, 1.8, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6522476B2/embodiment-3")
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
