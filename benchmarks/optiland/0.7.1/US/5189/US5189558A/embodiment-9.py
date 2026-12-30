"""Zoom lens, 9 elements, 6.9 to 38.8 mm, f/2.06 to 2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.34  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17, d19
    1: (0.7, 13.6, 3.885, 4.696, 0.098514),
    2: (7.606, 6.694, 2.8, 5.78, 0.096146),
    3: (13.0, 1.3, 6.58, 2.0, 0.103089),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.00036365, -6.6028e-06, -1.4291e-07),
    16: (0.0, -0.00027343, -8.5428e-06, 2.3185e-07),
}  # fmt: skip


def rows(d5, d10, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (49.0, 1.2, 1.84666),  # 1
        (24.621, 4.1, 1.60311),
        (-87.7864, 0.2, None),
        (17.6736, 3.2, 1.60311),
        (58.6771, d5, None),  # 5
        (151.1492, 0.9, 1.6968),
        (7.1029, 2.65, None),
        (-11.0922, 0.8, 1.60311),
        (10.2657, 1.8, 1.84666),
        (94.4742, d10, None),  # 10
        (INF, 1.7, None),
        (6.3725, 3.15, 1.6968),
        (-50.1345, 0.15, None),
        (27.7421, 2.7421, 1.84666),
        (5.0177, d15, None),  # 15
        (7.8414, 3.4, 1.60311),
        (-22.6625, d17, None),
        (INF, 6.0, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5189558A/embodiment-9")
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
