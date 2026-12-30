"""Zoom lens, 10 elements, 3.741 to 67.711 mm, f/1.853 to 3.53. Optiland 0.7.1.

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
    1: (0.6, 18.62, 9.11, 1.0, 1.779822),
    2: (13.989, 5.231, 2.372, 7.738, 1.779672),
    3: (17.136, 2.084, 9.11, 1.0, 1.780181),
}

ASPHERES = {  # surface: K, A4, A6
    8: (-4.21638, -0.00203538, 8.45995e-06),
    11: (-0.891691, -0.000107243, -7.16355e-07),
    12: (-8.21468, -1.37381e-05, -1.74784e-07),
    16: (0.494005, -0.00020552, -1.05605e-05),
}  # fmt: skip


def rows(d5, d10, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (49.919, 0.7, 1.80518),  # 1
        (19.615, 4.4, 1.60311),
        (-92.408, 0.15, None),
        (17.095, 2.6, 1.6968),
        (47.364, d5, None),  # 5
        (47.364, 0.65, 1.7725),
        (4.347, 1.99, None),
        (-6.281, 0.6, 1.66547),
        (5.246, 1.6, 1.80518),
        (-71.95, d10, None),  # 10
        (6.341, 3.9, 1.60602),
        (-12.81, 0.1, None),
        (12.499, 1.5, 1.60602),
        (-350.0, 0.5, 1.80518),
        (5.155, d15, None),  # 15
        (7.723, 2.16, 1.5145),
        (-51.103, d17, None),
        (INF, 3.2, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6542312B1/example-3")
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
out["f_group4"] = focal_length(build(table[15:17], first=16))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
