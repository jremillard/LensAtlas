"""Zoom lens, 7 elements, 9.25 to 52.5 mm, f/1.63 to 2.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d9, d15, d17
    1: (27.968, 2.9, 6.1, 5.0, 8.510929),
    2: (13.286, 17.581, 2.649, 8.451, 8.511075),
    3: (1.999, 28.869, 5.348, 5.752, 8.510484),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -0.00019345, -1.4283e-08, -4.5281e-08),
    10: (0.0, -1.3108e-05, -1.346e-07, 2.51e-10),
    14: (0.0, -0.00011599, 2.5408e-07, 1.2845e-10),
}  # fmt: skip


def rows(d4, d8, d9, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (31.353, 1.5, 1.84666),  # 1
        (19.918, 1.4, None),
        (21.437, 5.3, 1.713),
        (-403.794, d4, None),
        (-39.216, 1.1, 1.7725),  # 5
        (8.429, 2.1, None),
        (14.087, 3.0, 1.84666),
        (29.122, d8, None),
        (INF, d9, None),
        (15.958, 4.2, 1.7725),  # 10
        (-71.528, 5.3, None),
        (-20.112, 2.5, 1.84666),
        (23.352, 1.8, None),
        (22.6, 4.2, 1.713),
        (-15.967, d15, None),  # 15
        (INF, 5.0, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5543970A/embodiment-2")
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
