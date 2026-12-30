"""Zoom lens, 6 elements, 28.95 to 78 mm, f/3.62 to 9.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (10.93, 7.63314),
    2: (3.47, 36.352854),
    3: (1.38, 58.068753),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-4550.0, 0.0001736, 1.074e-06, 1.431e-08, 1.0321e-10),
    9: (39.47, 9.469e-05, 9.227e-07, -1.975e-09, 1.524e-10),
    10: (0.0, 1.503e-06, 6.886e-07, -1.226e-08, 1.938e-10),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (-20.3, 1.5, 1.786),  # 1
        (-1084.93, 0.31, None),
        (164.15, 4.6, 1.575),
        (-10.18, 0.87, 1.84665),
        (-14.58, 1.82, None),  # 5
        (-145.17, 2.78, 1.48749),
        (-11.66, 0.7, None),
        (INF, d8, None),
        (-58.0, 2.8, 1.66532),
        (-35.88, 4.82, None),  # 10
        (-10.01, 1.5, 1.72915),
        (-44.34, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6008953A/example-3")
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
