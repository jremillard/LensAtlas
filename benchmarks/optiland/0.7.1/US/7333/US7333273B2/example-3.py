"""Zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.6 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.93  # no value depends on it

POSITIONS = {  # d7, d12, d16, d21
    1: (34.4246, 1.8235, 9.2265, 38.49996),
    2: (9.4609, 6.0609, 4.9953, 51.50874),
    3: (1.1, 9.2463, 1.7982, 66.49996),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 6.4786e-06, 7.0007e-09, -5.0998e-11, 8.3527e-14),
}  # fmt: skip


def rows(d7, d12, d16, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (60.7025, 1.0, 1.6727),  # 1
        (20.1309, 0.15, 1.55389),
        (18.0307, 7.882, None),
        (-67.9454, 1.0, 1.51633),
        (33.0065, 5.1397, None),  # 5
        (49.5584, 3.2468, 1.84666),
        (256.707, d7, None),
        (111.0735, 2.5188, 1.58144),
        (-40.898, 0.1, None),
        (19.5663, 3.6188, 1.51633),  # 10
        (-42.8673, 1.0, 1.80518),
        (144.3448, d12, None),
        (INF, 3.061, None),
        (-43.931, 3.0, 1.80518),
        (-13.9063, 1.0, 1.7725),  # 15
        (41.4061, d16, None),
        (-124.996, 2.6553, 1.51633),
        (-18.7086, 0.1, None),
        (67.1213, 4.5017, 1.51633),
        (-15.4403, 1.0, 1.80518),  # 20
        (-46.9391, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7333273B2/example-3")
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
