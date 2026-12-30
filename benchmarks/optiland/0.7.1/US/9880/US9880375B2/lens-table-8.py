"""Zoom lens, 10 elements, 3.1 to 7.99 mm, f/1.4 to 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.15  # no value depends on it

POSITIONS = {  # d7, d8, d19
    1: (15.17, 6.39, 0.78),
    2: (5.61, 3.27, 3.06),
    3: (0.5, 0.5, 6.81),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -0.00028096, -3.6695e-06, 8.96363e-08, -2.69984e-09),
    19: (0.0, 0.000276278, 2.921e-06, -1.92687e-07, 2.24851e-09),
}  # fmt: skip


def rows(d7, d8, d19):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (19.787, 0.85, 1.83481),  # 1
        (7.075, 3.9, None),
        (101.316, 0.8, 1.497),
        (11.085, 2.73, None),
        (-16.593, 0.8, 1.43875),  # 5
        (11.665, 5.5, 1.72047),
        (-84.315, d7, None),
        (INF, d8, None),
        (19.529, 3.0, 1.497),
        (-19.282, 0.29, None),  # 10
        (13.67, 3.5, 1.497),
        (-15.993, 0.15, None),
        (-85.322, 0.8, 1.757),
        (8.086, 0.5, None),
        (9.26, 3.5, 1.59522),  # 15
        (-10.361, 0.15, None),
        (-15.147, 1.0, 1.6134),
        (4.8141616, 4.7, 1.59522),
        (-59.23464, d19, None),
        (INF, 2.0, 1.51633),  # 20
        (INF, 3.0, None),
        (INF, 0.5, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9880375B2/lens-table-8")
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
