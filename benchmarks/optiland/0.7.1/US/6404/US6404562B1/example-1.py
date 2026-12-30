"""Zoom lens, 5 elements, 39.5 to 86.6 mm, f/4.93 to 10.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (13.99, 8.757918),
    2: (7.6, 26.600038),
    3: (3.3, 52.926316),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.954, -8.5414e-05, -5.5834e-07, 5.022e-09, -5.2875e-11),
    2: (10.496, -3.5629e-05, -5.1437e-07, 1.2624e-08, -2.0548e-10),
    7: (0.0, 6.2259e-05, 1.3884e-06, -2.5428e-08, 1.9474e-10),
    8: (0.0, 1.1076e-05, 1.2035e-06, -2.2119e-08, 1.5124e-10),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (22.788, 1.7, 1.497),  # 1
        (28.834, 2.7, None),
        (29.89, 1.2, 1.80518),
        (16.019, 5.7, None),
        (39.063, 3.2, 1.51823),  # 5
        (-14.401, d6, None),
        (-133.0, 2.0, 1.497),
        (-133.664, 8.0, None),
        (-10.939, 1.1, 1.7432),
        (-24.956, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6404562B1/example-1")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
