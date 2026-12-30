"""Zoom lens, 5 elements, 3.3823 to 6.2138 mm, f/2.7961 to 3.8966. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.17  # no value depends on it

POSITIONS = {  # d3, d5, d9, d15
    1: (6.84942, 0.88683, 1.09699, 0.5),
    2: (4.63537, 0.97827, 3.24055, 0.5),
    3: (2.38995, 1.87262, 4.59993, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0010205, 2.3832e-05, -1.1154e-06, 3.7041e-08),
    4: (0.0, -0.0027833, -0.0001424, -8.5589e-06, 0.0),
    5: (0.0, -0.00018564, -8.7746e-05, 5.9383e-06, 0.0),
    7: (0.0, 0.0010193, -5.2543e-05, 6.9508e-06, 0.0),
    9: (0.0, 0.0017133, -9.2876e-05, -3.4357e-05, 0.0),
    11: (0.0, -0.00065926, 5.258e-06, 3.3478e-06, 0.0),
}  # fmt: skip


def rows(d3, d5, d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-6.1, 3.5, 1.8061),  # 1
        (INF, 3.5, 1.8061),
        (INF, d3, None),
        (364.3, 4.33, 1.744),
        (-5.64, d5, None),  # 5
        (INF, 0.0, None),
        (7.09, 4.0, 1.6204),
        (-3.25, 0.7, 1.7552),
        (3.84, d9, None),
        (9.05, 1.63, 1.6204),  # 10
        (-7.51, 0.85, None),
        (INF, 1.44, 1.5477),
        (INF, 0.2, None),
        (INF, 0.6, 1.5163),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7085072B2/embodiment-13")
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
