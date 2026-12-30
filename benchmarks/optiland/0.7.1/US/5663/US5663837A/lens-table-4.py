"""Zoom lens, 5 elements, 39 to 78 mm, f/4.1 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (11.77, 12.12552),
    2: (7.48, 23.43579),
    3: (2.01, 52.27528),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.5966, -0.0003019, -4.545e-06, -4.977e-10, -1.86e-10),
    4: (-0.7843, -0.0001532, -3.449e-06, 4.114e-08, 3.417e-11),
    8: (-0.7009, 3.928e-05, 3.371e-07, -2.399e-09, 2.805e-11),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (400.0, 1.5, 1.6727),  # 1
        (31.549, 0.3, None),
        (19.64, 3.3, 1.58518),
        (17.037, 2.3, None),
        (59.105, 3.4, 1.5186),  # 5
        (-10.847, 2.2, None),
        (INF, d7, None),
        (-39.761, 2.3, 1.58518),
        (-20.501, 4.25, None),
        (-11.178, 1.5, 1.717),  # 10
        (-62.82, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5663837A/lens-table-4")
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
