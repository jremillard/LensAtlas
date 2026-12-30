"""Zoom lens, 9 elements, 1 to 3 mm, f/2.79 to 4.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d14, d17, d19
    1: (3.09, 0.72, 0.73, 0.215217),
    2: (1.23, 2.16, 0.54, 0.219634),
    3: (0.43, 3.25, 0.71, 0.214411),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.18387, -0.123425, -0.14117, -0.116649, -0.580479),
}  # fmt: skip


def rows(d8, d14, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (6.069, 0.41, 1.772499),  # 1
        (-75.425, 0.07, None),
        (4.051, 0.15, 1.712995),
        (1.721, 0.49, None),
        (-5.831, 0.15, 1.743997),  # 5
        (1.548, 0.32, None),
        (1.892, 0.33, 1.84666),
        (4.061, d8, None),
        (INF, 0.13, None),
        (0.832, 0.4, 1.7433),  # 10
        (2.148, 0.09, 1.805181),
        (0.758, 0.15, None),
        (3.359, 0.25, 1.772499),
        (-3.39, d14, None),
        (13.442, 0.3, 1.772499),  # 15
        (-2.616, 0.09, 1.84666),
        (-4.542, d17, None),
        (INF, 0.55, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6844986B2/embodiment-1")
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
