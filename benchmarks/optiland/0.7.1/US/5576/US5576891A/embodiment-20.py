"""Zoom lens, 7 elements, 39.136 to 101.782 mm, f/4.6 to 9.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (15.94, 7.023668),
    2: (7.64, 30.781759),
    3: (2.5, 69.069942),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (10.33254, -2.6319e-05, 1.97929e-07, -8.64119e-09, 5.72528e-11),
    11: (0.27444, -4.97409e-06, 1.1488e-08, -6.75621e-10, 1.97041e-12),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (15.695, 2.14, 1.56732),  # 1
        (31.512, 1.62, None),
        (-17.339, 1.5, 1.835),
        (15.75, 0.1, None),
        (15.429, 3.94, 1.58913),  # 5
        (-19.859, 1.47, None),
        (67.647, 3.15, 1.58313),
        (-18.708, 0.5, None),
        (INF, d9, None),
        (-59.339, 2.93, 1.70154),  # 10
        (-20.945, 2.98, None),
        (-15.666, 1.5, 1.7433),
        (-278.538, 3.0, None),
        (-19.901, 1.8, 1.5168),
        (-44.145, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5576891A/embodiment-20")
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
