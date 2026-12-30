"""Zoom lens, 10 elements, 3.731 to 51.618 mm, f/1.873 to 3.078. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.19  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17, d19
    1: (0.6, 15.352, 7.813, 1.01, 1.646697),
    2: (11.578, 4.374, 2.252, 6.571, 1.646548),
    3: (14.101, 1.851, 6.088, 2.735, 1.647064),
}

ASPHERES = {  # surface: K, A4, A6
    8: (1.40916, 0.00060957, -3.78572e-05),
    11: (-1.21032, -7.12512e-05, -9.78022e-07),
    12: (-5.03009, 1.36784e-05, -1.49776e-06),
    16: (0.990801, -0.000450292, -2.24956e-05),
}  # fmt: skip


def rows(d5, d10, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (33.25, 0.7, 1.80518),  # 1
        (16.15, 4.1, 1.60311),
        (-121.024, 0.15, None),
        (14.261, 2.35, 1.60311),
        (42.353, d5, None),  # 5
        (42.353, 0.5, 1.806),
        (4.089, 1.97, None),
        (-6.325, 0.6, 1.66547),
        (4.388, 1.9, 1.80518),
        (-274.744, d10, None),  # 10
        (6.51, 3.55, 1.60602),
        (-10.819, 0.57, None),
        (11.074, 1.4, 1.51633),
        (-350.0, 0.5, 1.84666),
        (5.629, d15, None),  # 15
        (7.425, 2.05, 1.5145),
        (-32.443, d17, None),
        (INF, 2.6, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6542312B1/example-2")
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
out["f_group3"] = focal_length(build(table[10:15], first=11))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
