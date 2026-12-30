"""Zoom projection lens, 15 elements, 15.91 to 30.85 mm, f/2.29 to 3.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d2, d13, d25, d29
    1: (1.13, 25.55, 34.0, 0.4928903),
    2: (5.07, 9.31, 46.32, 0.5145449),
    3: (1.04, 1.07, 58.58, 0.5004643),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-85.9147, 5.94999e-05, -2.11612e-07, 1.80474e-09, -9.42222e-12, 2.91574e-14),
    22: (0.0, 9.66274e-06, -4.61666e-08, -3.29126e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d13, d25, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (232.431, 2.5, 1.5168),  # 1
        (-200.84, d2, None),
        (87.738, 2.0, 1.7433),
        (13.565, 5.5, None),
        (-31.648, 2.0, 1.8042),  # 5
        (15.063, 5.68, 1.8061),
        (-39.456, 2.36, None),
        (-12.873, 2.65, 1.713),
        (-23.58, 0.2, None),
        (241.77, 3.72, 1.8061),  # 10
        (-30.378, 0.7, None),
        (-23.363, 1.8, 1.71736),
        (-45.27, d13, None),
        (37.327, 4.9, 1.497),
        (-62.8, 0.2, None),  # 15
        (26.544, 4.08, 1.497),
        (949.899, 3.01, None),
        (-50.568, 1.0, 1.7725),
        (14.59, 5.53, 1.51742),
        (73.098, 2.27, None),  # 20
        (31.776, 5.6, 1.6935),
        (-42.607, 1.5, None),
        (-160.191, 1.35, 1.835),
        (17.544, 10.0, 1.48749),
        (-24.693, d25, None),  # 25
        (-100.0, 3.0, 1.7725),
        (-44.0, 0.63, None),
        (INF, 3.0, 1.48745),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7394599B2/table-3")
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
