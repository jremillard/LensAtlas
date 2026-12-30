"""Zoom lens, 7 elements, 36.22 to 67.55 mm, f/4.7 to 7.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (3.467, 9.543, 10.347861),
    2: (7.609, 5.401, 20.096553),
    3: (11.065, 1.945, 32.980904),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 9.3664e-05, -5.1245e-07, 1.2176e-08),
    14: (0.0, 9.0205e-05, 1.7243e-08, 3.6974e-10),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (12.805, 1.2, 1.80518),  # 1
        (10.18, 0.5, None),
        (10.15, 3.62, 1.48749),
        (28.638, d4, None),
        (INF, 2.1, None),  # 5
        (-8.094, 1.0, 1.7859),
        (-10.815, 1.12, None),
        (-25.05, 1.6, 1.48749),
        (-12.081, 0.2, None),
        (-93.749, 2.21, 1.50137),  # 10
        (-14.745, d11, None),
        (-17.691, 1.4, 1.48749),
        (-22.027, 1.34, None),
        (-15.635, 1.7, 1.51633),
        (131.887, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5216547A/embodiment-5")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
