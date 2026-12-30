"""Zoom lens, embodiment 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d16, d20
    1: (0.17, 2.39, 0.93, 0.17, 0.8737767),
    2: (1.96, 0.6, 0.45, 0.64, 0.9020118),
    3: (2.46, 0.1, 0.93, 0.17, 0.9072988),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-1.21, 0.008608, -0.03275, 0.008391, -0.007306),
    12: (-426.4, 0.004438, -0.03434, 0.0, 0.0),
    16: (-86.64, -0.02633, 0.1315, -0.1822, 0.07972),
    17: (-152.9, 0.09781, -0.1234, 0.0, 0.0),
    18: (-27.19, 0.2309, -0.158, 0.04776, 0.0),
}  # fmt: skip


def rows(d5, d10, d13, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (17.63, 0.17, 1.92286),  # 1
        (3.73, 0.96, 1.804),
        (-14.0, 0.04, None),
        (2.91, 0.47, 1.834),
        (6.27, d5, None),  # 5
        (5.66, 0.12, 1.88299),
        (0.97, 0.46, None),
        (-1.14, 0.12, 1.71999),
        (1.33, 0.46, 1.84665),
        (-7.71, d10, None),  # 10
        (1.66, 0.49, 1.58312),
        (-19.39, 0.17, None),
        (INF, d13, None),
        (1.64, 0.12, 1.92286),
        (0.92, 0.65, 1.6779),  # 15
        (-4.74, d16, None),
        (-5.9, 0.12, 1.6935),
        (3.95, 0.18, None),
        (INF, 0.85, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5818646A/embodiment-7")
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
