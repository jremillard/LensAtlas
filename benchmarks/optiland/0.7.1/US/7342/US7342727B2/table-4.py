"""Zoom lens, 8 elements, 4.85 to 14.07 mm, f/2.87 to 4.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.24  # no value depends on it

POSITIONS = {  # d2, d6, d14, d16, d20
    1: (3.346, 20.044, 5.317, 2.583, 1.01377),
    2: (4.297, 7.578, 12.904, 1.944, 1.01187),
    3: (6.3, 2.399, 21.974, 1.02, 1.01376),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.000225315, -1.03693e-05, 3.14652e-07, -4.22134e-09),
    4: (0.0, -0.000155651, -1.80738e-05, 6.02111e-07, -1.34672e-08),
    8: (0.0, -0.000310648, 1.88975e-05, -2.5384e-06, 9.30777e-08),
    9: (0.0, -0.000107862, 2.53124e-05, -3.50177e-06, 1.41052e-07),
    15: (0.0, 0.000338739, -1.94395e-05, -1.93926e-07, -2.29068e-08),
    16: (0.0, 0.000691896, -9.04513e-06, -1.83272e-06, 0.0),
}  # fmt: skip


def rows(d2, d6, d14, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (32.727, 0.9, 1.697),  # 1
        (11.249, d2, None),
        (928.175, 1.2, 1.77377),
        (7.066, 2.34, None),
        (14.852, 2.8, 1.84666),  # 5
        (90.822, d6, None),
        (INF, 0.15, None),
        (8.544, 3.099, 1.58313),
        (-26.882, 1.2, None),
        (37.037, 2.582, 1.48749),  # 10
        (-7.508, 0.8, 1.5927),
        (7.062, 1.39, None),
        (14.365, 2.15, 1.48749),
        (-14.873, d14, None),
        (13.196, 1.6, 1.77377),  # 15
        (18.772, d16, None),
        (INF, 1.2, 1.5168),
        (INF, 0.6, None),
        (INF, 0.5, 1.5168),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7342727B2/table-4")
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
