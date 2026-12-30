"""Zoom lens, 8 elements, 4.33 to 10.28 mm, f/2.73 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d12, d14, d16
    1: (11.64, 1.44, 3.096, 1.000013),
    2: (5.48, 4.89, 2.892, 0.9998645),
    3: (1.4, 10.18, 2.559, 1.000102),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (0.0, -0.00137618, -5.03401e-05, 1.57384e-06, -2.30976e-07, -3.26464e-09, 4.00882e-10, 1.97709e-11, -1.97909e-12),
    8: (0.0, -0.000310801, -9.60865e-06, 1.38603e-06, -1.17724e-07, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, 0.0004872, 4.48027e-05, -1.67451e-06, 4.32123e-07, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, -0.000244272, 2.1349e-05, -1.6014e-06, 5.24693e-08, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (40.685, 1.0, 1.7725),  # 1
        (7.403, 0.95, None),
        (14.152, 1.0, 1.7433),
        (4.479, 1.41, None),
        (8.729, 2.01, 1.72825),  # 5
        (INF, d6, None),
        (INF, 1.0, None),
        (5.652, 3.87, 1.744),
        (-14.306, 0.8, 1.80518),
        (5.615, 0.35, None),  # 10
        (11.62, 1.55, 1.63854),
        (-13.784, d12, None),
        (13.554, 1.65, 1.48749),
        (-98.025, d14, None),
        (INF, 3.25, 1.5168),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6771433B2/embodiment-6")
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
