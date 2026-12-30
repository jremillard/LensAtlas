"""Zoom lens, 13 elements, 16.4 to 43.7 mm, f/4 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.82  # no value depends on it

POSITIONS = {  # d8, d13, d16, d22
    1: (44.25, 3.2, 15.4, 37.34),
    2: (26.33, 6.43, 12.16, 42.79),
    3: (12.94, 11.29, 7.3, 50.61),
    4: (4.9, 16.19, 2.4, 60.76),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-1.0, -2.5e-05, -1.31e-08, -1.13e-10),
    17: (-1.0, -1.62e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d13, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (35.0, 1.62, 1.7725),  # 1
        (16.0, 9.96, None),
        (430.16, 1.5, 1.713),
        (24.75, 2.02, None),
        (32.579, 2.2, 1.52538),  # 5
        (29.99, 4.86, None),
        (90.458, 3.0, 1.80518),
        (-198.474, d8, None),
        (50.501, 2.72, 1.48749),
        (-50.501, 1.78, None),  # 10
        (39.866, 4.43, 1.48749),
        (-21.7, 1.3, 1.64769),
        (-70.28, d13, None),
        (-54.61, 2.35, 1.80518),
        (-17.593, 1.4, 1.762),  # 15
        (110.0, d16, None),
        (122.122, 0.24, 1.52972),
        (133.3, 4.56, 1.61272),
        (-29.61, 0.2, None),
        (-552.04, 1.3, 1.8061),  # 20
        (21.243, 5.34, 1.48749),
        (-70.28, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7106520B2/embodiment-1")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
