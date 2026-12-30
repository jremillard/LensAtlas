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
    1: (3718.8, 43.7, 190.9381),
    2: (3717.2, 18.04, 226.6935),
    3: (3715.5, 2.0, 263.1674),
}


def rows(d8, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (84.11185, 3.8, 1.834),  # 1
        (46.7579, 6.72, None),
        (76.26586, 3.8, 1.834),
        (66.02314, 12.15, None),
        (-161.72941, 3.8, 1.713),  # 5
        (164.16688, 0.3, None),
        (82.55982, 8.0, 1.726179),
        (-1955.58972, d8, None),
        (177.77296, 6.0, 1.713),
        (-440.77802, 0.3, None),  # 10
        (79.09526, 5.0, 1.554694),
        (230.48676, 21.56, None),
        (INF, 4.87, None),
        (-68.37233, 3.8, 1.820979),
        (131.34733, 5.85, None),  # 15
        (-139.94204, 7.06, 1.713),
        (-76.61984, 0.3, None),
        (282.31775, 8.0, 1.612013),
        (-65.60355, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5644435A/embodiment-6")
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
