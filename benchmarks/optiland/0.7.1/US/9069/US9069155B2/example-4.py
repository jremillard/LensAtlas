"""Zoom lens, 13 elements, 4.89 to 105.19 mm, f/1.67 to 3.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.24  # no value depends on it

POSITIONS = {  # d7, d14, d19, d25
    1: (0.85, 25.58, 8.44, 9.43),
    2: (25.14, 1.3, 15.4, 2.47),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    13: (0.2743806, -0.0044459235, 0.00064719476, 3.4892998e-05, -3.4316256e-07, -1.5251442e-06, -5.3299977e-07, -6.3261941e-08, 2.2036927e-08),
    14: (0.1775194, -0.0043168006, 0.00035886803, 4.4270413e-05, -1.1801232e-06, -1.6299147e-06, -5.1630544e-07, -8.0400932e-08, 2.1946874e-08),
    17: (0.0047553, 1.5026084e-05, 0.00013729552, -6.9058263e-06, 9.9374046e-07, -5.5646349e-08, -3.100618e-09, 9.8525496e-10, -9.6613384e-11),
}  # fmt: skip


def rows(d7, d14, d19, d25):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (58.0786, 1.3, 1.84666),  # 1
        (30.2459, 5.36, 1.60311),
        (119.8923, 0.1, None),
        (47.9775, 3.75, 1.497),
        (322.928, 0.1, None),  # 5
        (26.8566, 3.45, 1.713),
        (68.4063, d7, None),
        (48.7068, 0.6, 1.7859),
        (5.5529, 3.2, None),
        (-35.1065, 0.61, 1.90366),  # 10
        (8.2605, 2.8, 1.92286),
        (108.0292, 0.1, None),
        (17.5, 0.9, 1.50957),
        (33.273, d14, None),
        (INF, 1.4, None),  # 15
        (9.8318, 3.1, 1.80348),
        (45.4534, 0.1, None),
        (10.2, 0.6, 1.94595),
        (7.15, d19, None),
        (20.3124, 2.55, 1.48749),  # 20
        (-15.4923, 0.4, None),
        (-10.5957, 0.55, 1.92286),
        (-15.3145, 0.1, None),
        (-76.7516, 1.8, 1.60311),
        (-16.5776, d25, None),  # 25
        (INF, 1.61, 1.5168),
        (INF, 1.36, None),
        (INF, 0.32, 1.5168),
        (INF, 0.75, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9069155B2/example-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
print(json.dumps(out))
