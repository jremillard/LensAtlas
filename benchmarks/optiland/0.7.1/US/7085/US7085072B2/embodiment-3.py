"""Zoom lens, 6 elements, 3.333 to 5.6108 mm, f/2.7966 to 3.6229. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.17  # no value depends on it

POSITIONS = {  # d3, d6, d7, d10, d14
    1: (0.85, 5.93345, 1.6733, 3.15718, 0.5),
    2: (3.9141, 2.86935, 0.96399, 3.86649, 0.5),
    3: (5.93345, 0.85, 0.0, 4.83048, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0015899, -6.1847e-06, 3.3333e-08, 6.2797e-09),
    3: (0.0, 0.0004761, 2.4854e-06, -8.9182e-08, 0.0),
    4: (0.0, 0.0015951, 7.7248e-05, -7.6218e-07, 0.0),
    6: (0.0, 0.00096206, 6.2865e-05, -7.8818e-07, 0.0),
    8: (0.0, -0.00095143, 3.9724e-05, -7.0827e-06, 0.0),
    10: (0.0, 0.0047104, 0.00022455, 7.5432e-05, 0.0),
}  # fmt: skip


def rows(d3, d6, d7, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-6.31, 3.5, 1.8061),  # 1
        (INF, 4.0, 1.8061),
        (-9.81, d3, None),
        (-5.1, 0.7, 1.623),
        (4.08, 1.59, 1.744),  # 5
        (-49.37, d6, None),
        (INF, d7, None),
        (3.72, 4.2, 1.6204),
        (-3.5, 1.62, 1.7552),
        (-24.79, d10, None),  # 10
        (INF, 1.44, 1.5477),
        (INF, 0.2, None),
        (INF, 0.6, 1.5163),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7085072B2/embodiment-3")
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
