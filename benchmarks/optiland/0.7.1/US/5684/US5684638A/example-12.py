"""Zoom lens, 5 elements, 38 to 105 mm, f/4.6 to 9.2. Optiland 0.7.1.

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
    1: (15.714, 8.41653),
    2: (7.475, 32.137607),
    3: (2.466, 71.989673),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 7.8584e-05, 3.3153e-07, 9.6265e-09, -1.4818e-10, 1.6452e-12),
    7: (-1.4605, 4.1157e-05, -1.4441e-07, 1.4753e-08, -2.1923e-10, 1.176e-12),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (INF, 2.0, 1.6727),  # 1
        (69.831, 1.3, None),
        (164.604, 9.3, 1.80518),
        (52.339, 6.1, 1.60311),
        (-14.878, 1.0, None),  # 5
        (INF, d6, None),
        (-55.441, 3.0, 1.58423),
        (-28.457, 5.0, None),
        (-11.955, 1.5, 1.72916),
        (-60.959, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5684638A/example-12")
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
