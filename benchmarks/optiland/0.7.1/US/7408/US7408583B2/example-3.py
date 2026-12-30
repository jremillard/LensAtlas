"""Zoom lens, 11 elements, 4.7 to 18.33 mm, f/2.8 to 4.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d8, d11, d20, d26
    1: (6.292, 13.325, 0.5, 1.166, 1.187847),
    2: (2.96, 5.877, 6.977, 5.469, 1.185918),
    3: (1.3, 0.7, 2.315, 16.967, 1.179031),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.0017397967, -9.1160979e-05, 2.9224094e-06, -4.0584567e-08),
    6: (0.0, 0.0016445071, -8.8694544e-05, 2.74702e-06, -3.6829935e-08),
    19: (0.0, -0.0010051789, -4.3416227e-05, -9.4308727e-07, 0.0),
    21: (0.0, -0.0011122267, 6.9843781e-05, -5.6596129e-06, 1.6600757e-08),
    22: (0.0, 0.0010462187, 1.6953135e-05, -1.3778696e-06, 0.0),
}  # fmt: skip


def rows(d4, d8, d11, d20, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (30.875, 0.954, 1.85),  # 1
        (9.153, 2.354, None),
        (INF, 10.1, 1.84666),
        (INF, d4, None),
        (-15.727, 1.1, 1.522),  # 5
        (12.473, 0.918, None),
        (12.002, 1.5, 1.80518),
        (94.922, d8, None),
        (84.102, 1.948, 1.691),
        (-9.398, 0.8, 1.84666),  # 10
        (-18.254, d11, None),
        (INF, 0.722, None),
        (6.914, 2.634, 1.67),
        (-178.846, 0.5, None),
        (-110.237, 3.6, 1.713),  # 15
        (-6.743, 0.01, 1.514),
        (-6.743, 1.0, 1.834),
        (7.808, 0.897, None),
        (10.638, 1.818, 1.84506),
        (8.447, d20, None),  # 20
        (-16.174, 2.116, 1.522),
        (-5.13, 0.6, None),
        (INF, 1.667, 1.5168),
        (INF, 0.556, None),
        (INF, 0.833, 1.5168),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7408583B2/example-3")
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
