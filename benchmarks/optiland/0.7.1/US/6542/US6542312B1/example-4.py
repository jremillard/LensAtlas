"""Zoom lens, 10 elements, 3.698 to 52.326 mm, f/1.858 to 3.061. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.18  # no value depends on it

POSITIONS = {  # d5, d10, d16, d18, d20
    1: (0.6, 14.98, 7.491, 1.009, 4.391115),
    2: (11.258, 4.322, 1.723, 6.777, 4.390749),
    3: (13.722, 1.858, 5.79, 2.71, 4.391007),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (-1.60285, 0.000326669, -1.36801e-06, 2.37367e-07),
    12: (-1.9373, 0.000249392, -3.98746e-06, 1.42772e-07),
    17: (-0.523866, 1.57946e-05, -1.12795e-06, -4.55207e-08),
}  # fmt: skip


def rows(d5, d10, d16, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (35.088, 0.7, 1.80518),  # 1
        (15.861, 4.2, 1.60311),
        (-169.488, 0.15, None),
        (14.758, 2.45, 1.6968),
        (46.48, d5, None),  # 5
        (48.342, 0.5, 1.806),
        (3.931, 2.02, None),
        (-6.559, 0.55, 1.66547),
        (4.179, 1.9, 1.80518),
        (-450.0, d10, None),  # 10
        (6.944, 3.5, 1.60602),
        (-11.03, 1.35, None),
        (-8.593, 0.5, 1.76182),
        (12.115, 0.61, None),
        (-486.326, 2.0, 1.51633),  # 15
        (-6.997, d16, None),
        (8.848, 1.9, 1.5145),
        (-486.662, d18, None),
        (INF, 2.6, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6542312B1/example-4")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_group3"] = focal_length(build(table[10:16], first=11))
out["f_group4"] = focal_length(build(table[16:18], first=17))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
