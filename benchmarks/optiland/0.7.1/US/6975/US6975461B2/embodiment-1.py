"""Zoom lens, 8 elements, 8 to 38 mm, f/2.8 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.4  # no value depends on it

POSITIONS = {  # d2, d8, d14, d20
    1: (0.6, 24.9, 5.22, 0.805185),
    2: (8.06, 11.88, 11.09, 0.807039),
    3: (11.43, 1.94, 22.34, 0.809825),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -4.4325e-06, -2.5463e-08, 0.0),
    10: (0.0, -0.00014676, -2.946e-07, -1.391e-07),
    11: (0.0, 7.6053e-06, -6.2878e-07, -1.1514e-07),
}  # fmt: skip


def rows(d2, d8, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (19.473, 3.38, 1.43875),  # 1
        (-113.217, d2, None),
        (86.212, 0.9, 1.883),
        (8.44, 3.31, None),
        (-20.703, 0.8, 1.7725),  # 5
        (59.19, 0.62, None),
        (21.371, 2.59, 1.76182),
        (-44.775, d8, None),
        (INF, 0.97, None),
        (10.661, 2.97, 1.497),  # 10
        (-24.72, 0.1, None),
        (7.605, 2.8, 1.497),
        (10.736, 1.44, 1.84666),
        (5.307, d14, None),
        (19.733, 2.8, 1.6968),  # 15
        (INF, 5.64, None),
        (INF, 1.6, 1.51633),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6975461B2/embodiment-1")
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
