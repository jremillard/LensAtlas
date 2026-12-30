"""Zoom lens, 6 elements, 24 to 48 mm, f/4.3 to 8.59. Optiland 0.7.1.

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

POSITIONS = {  # d9, d13
    1: (5.4, 6.326103),
    2: (3.08, 12.932066),
    3: (0.34, 28.532276),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, 0.000257305, 4.58244e-06, -1.08442e-07, 5.15567e-09, 0.0),
    10: (0.0, 0.000183292, -3.38731e-06, 3.70586e-07, -1.05634e-08, 1.13743e-10),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (10.307, 1.25, 1.60342),  # 1
        (15.576, 1.1, None),
        (-13.492, 0.8, 1.84666),
        (-28.985, 0.85, None),
        (INF, 1.3, None),  # 5
        (-40.342, 1.3, 1.58306),
        (-48.693, 0.2, None),
        (19.747, 2.5, 1.51633),
        (-10.539, d9, None),
        (-29.118, 1.9, 1.58306),  # 10
        (-23.584, 4.52, None),
        (-7.278, 1.1, 1.712995),
        (-29.059, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6384986B1/example-8")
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
