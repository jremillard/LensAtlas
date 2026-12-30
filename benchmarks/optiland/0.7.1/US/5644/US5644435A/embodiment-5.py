"""Zoom projection lens, 9 elements, 117 to 187.2 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d19
    1: (3719.0, 43.62, 190.9507),
    2: (3717.7, 18.01, 226.722),
    3: (3716.4, 2.0, 263.2209),
}


def rows(d8, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (83.97432, 3.8, 1.806),  # 1
        (46.70251, 6.68, None),
        (75.47414, 3.8, 1.806),
        (64.1665, 12.31, None),
        (-167.19973, 3.8, 1.713),  # 5
        (165.96583, 0.3, None),
        (81.10987, 8.0, 1.701215),
        (-2448.18779, d8, None),
        (171.65234, 6.0, 1.713),
        (-474.39115, 0.3, None),  # 10
        (79.41413, 5.0, 1.542414),
        (235.59711, 21.32, None),
        (INF, 4.92, None),
        (-67.96841, 3.8, 1.795407),
        (128.02032, 5.96, None),  # 15
        (-140.50475, 7.1, 1.713),
        (-76.51524, 0.3, None),
        (268.32473, 8.0, 1.595464),
        (-65.75338, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5644435A/embodiment-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
