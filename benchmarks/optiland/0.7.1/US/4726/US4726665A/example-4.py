"""Zoom lens, 7 elements, 36.15 to 68 mm, f/3.5 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d14
    1: (37.795, 1.0, 37.993371),
    2: (1.1, 16.815, 37.986219),
}

ASPHERES = {  # surface: K, A4, A6
    3: (-0.34763, 1.3675e-06, -1.3077e-09),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (274.724, 1.8, 1.834),  # 1
        (21.981, 3.79, None),
        (28.667, 5.792, 1.80518),
        (80.387, d4, None),
        (29.105, 3.494, 1.734),  # 5
        (-693.812, 2.0, None),
        (18.841, 3.918, 1.67003),
        (72.423, 0.702, None),
        (-428.538, 3.473, 1.80518),
        (15.163, 5.559, None),  # 10
        (153.119, 2.558, 1.5927),
        (-36.48, d12, None),
        (-1776.573, 2.0, 1.51633),
        (236.157, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4726665A/example-4")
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
print(json.dumps(out))
