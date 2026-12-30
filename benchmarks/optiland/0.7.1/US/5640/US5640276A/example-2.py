"""Zoom lens, 11 elements, 39.1 to 145.5 mm, f/4.6 to 8. Optiland 0.7.1.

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

POSITIONS = {  # d3, d15, d19, d21
    1: (5.0, 16.307, 3.053, 6.987635),
    2: (19.933, 6.037, 9.42, 24.069028),
    3: (28.257, 1.501, 8.129, 63.367928),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.0725e-08, -2.4135e-10, 2.5687e-12, 0.0),
    10: (0.0, 4.825e-05, 8.1447e-08, -4.3664e-10, 1.1008e-12),
    18: (0.0, 1.1855e-05, 3.2106e-08, -4.4419e-10, 2.0139e-12),
}  # fmt: skip


def rows(d3, d15, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (27.394, 2.0, 1.80518),  # 1
        (21.53, 5.0, 1.48749),
        (75.081, d3, None),
        (-34.658, 1.5, 1.7725),
        (14.699, 1.16, None),  # 5
        (22.069, 3.0, 1.76182),
        (-55.983, 1.5, None),
        (INF, 1.5, None),
        (63.591, 3.0, 1.51633),
        (-22.788, 1.32, None),  # 10
        (-20.907, 1.5, 1.7847),
        (49.572, 5.0, 1.51633),
        (-15.8, 0.2, None),
        (-74.219, 3.0, 1.51633),
        (-18.573, d15, None),  # 15
        (-78.402, 4.0, 1.80518),
        (-23.033, 1.88, None),
        (-18.324, 1.8, 1.7725),
        (316.732, d19, None),
        (-31.843, 2.0, 1.804),  # 20
        (-436.239, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5640276A/example-2")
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
