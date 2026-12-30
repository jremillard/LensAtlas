"""Zoom lens, 7 elements, 36.17 to 103.49 mm, f/3.97 to 11.35. Optiland 0.7.1.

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

POSITIONS = {  # d8, d14
    1: (15.5, 4.390967),
    2: (6.84, 30.914277),
    3: (3.33, 61.66999),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (7.5594, -9.1595e-05, -9.1569e-07, 1.7094e-08, -2.5636e-10, 0.0),
    9: (8.3392, 6.5726e-05, 1.7278e-07, -2.4038e-10, 1.1693e-10, -4.6672e-13),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-31.53, 1.1, 1.6668),  # 1
        (-77.84, 1.1, None),
        (106.56, 2.05, 1.5254),
        (122.04, 5.0, None),
        (33.95, 0.92, 1.834),  # 5
        (17.48, 3.77, 1.5182),
        (-14.24, 1.0, None),
        (INF, d8, None),
        (-29.68, 2.35, 1.5254),
        (-27.39, 5.04, None),  # 10
        (-26.39, 1.31, 1.5163),
        (-37.75, 3.75, None),
        (-14.5, 1.62, 1.7292),
        (-54.38, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6459536B2/example-4")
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
