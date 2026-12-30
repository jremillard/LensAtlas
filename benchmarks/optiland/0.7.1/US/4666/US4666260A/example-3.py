"""Telephoto lens, 10 elements, 200 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d8, d13, d19
    1: (INF, 10.17, 7.41, 79.538834),
    2: (301.8, 12.5, 59.15, 75.703601),
}


def rows(d8, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (94.721, 5.0, 1.48749),  # 1
        (272.535, 0.5, None),
        (55.467, 9.73, 1.497),
        (-2363.353, 0.5, None),
        (42.491, 7.07, 1.497),  # 5
        (94.39, 2.96, None),
        (180.755, 2.8, 1.6134),
        (30.633, d8, None),
        (-60.559, 2.5, 1.63636),
        (-401.868, 3.71, 1.6968),  # 10
        (-89.719, 0.2, None),
        (141.85, 3.8, 1.7725),
        (-428.544, d13, None),
        (-207.666, 2.79, 1.80518),
        (-69.894, 0.1, None),  # 15
        (-83.678, 5.5, 1.7725),
        (52.083, 39.67, None),
        (87.211, 5.0, 1.51633),
        (-285.41, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4666260A/example-3")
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
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
print(json.dumps(out))
