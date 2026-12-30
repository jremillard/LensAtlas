"""Zoom lens, 10 elements, 82 to 196 mm, f/4.6 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d10, d15, d19
    1: (1.7081, 13.4838, 24.1241, 19.9208, 44.382084),
    2: (21.0456, 13.354, 13.3204, 11.5168, 63.71456),
    3: (36.7911, 17.2532, 3.0445, 2.1481, 79.453561),
}


def rows(d4, d8, d10, d15, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (48.464, 2.0, 1.80518),  # 1
        (35.624, 0.7, None),
        (37.996, 6.0, 1.5186),
        (-288.508, d4, None),
        (-578.364, 1.5, 1.7481),  # 5
        (25.355, 1.0, None),
        (26.777, 3.0, 1.71736),
        (87.319, d8, None),
        (-35.307, 1.5, 1.7481),
        (-56.44, d10, None),  # 10
        (INF, 3.0, 1.65844),
        (-39.665, 0.2, None),
        (43.053, 5.0, 1.5186),
        (-33.994, 1.7, 1.80518),
        (-146.495, d15, None),  # 15
        (125.996, 3.5, 1.71736),
        (-36.572, 1.0, None),
        (-35.907, 1.5, 1.77279),
        (30.932, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5325233A/embodiment-1")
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
