"""Zoom lens, 7 elements, 3.333 to 7.3516 mm, f/2.8 to 4.3128. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.17  # no value depends on it

POSITIONS = {  # d3, d7, d13, d15, d19
    1: (1.17677, 5.62503, 2.04722, 0.85, 0.5),
    2: (2.15103, 2.28536, 4.39828, 0.86436, 0.5),
    3: (0.7119, 0.85, 7.24757, 0.88956, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00023347, -1.3484e-07, 1.6555e-07),
    4: (0.0, 0.0030497, -0.00012895, 3.702e-06),
    7: (0.0, 0.00034589, -6.3116e-05, -2.0139e-06),
    9: (0.0, -0.00090134, -3.0104e-05, 2.6988e-07),
    13: (0.0, 0.0030206, 9.5433e-05, 1.7108e-05),
    15: (0.0, 0.0015012, -5.2996e-05, 1.5048e-06),
}  # fmt: skip


def rows(d3, d7, d13, d15, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-10.45, 3.5, 1.8061),  # 1
        (INF, 3.5, 1.8061),
        (INF, d3, None),
        (-4.35, 0.85, 1.5317),
        (5.19, 0.2, None),  # 5
        (7.27, 1.46, 1.7552),
        (-18.95, d7, None),
        (INF, 0.0, None),
        (5.13, 2.48, 1.6204),
        (-10.99, 0.1, None),  # 10
        (7.19, 1.49, 1.6204),
        (-6.76, 0.85, 1.7552),
        (5.38, d13, None),
        (-27.68, 3.12, 1.6204),
        (-5.66, d15, None),  # 15
        (INF, 1.44, 1.5477),
        (INF, 0.2, None),
        (INF, 0.6, 1.5163),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7085072B2/embodiment-8")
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
