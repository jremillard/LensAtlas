"""Zoom projection lens, 8 elements, 117 to 175.5 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d17
    1: (3722.0, 44.09, 190.1389),
    2: (3721.2, 18.72, 219.135),
    3: (3720.5, 1.8, 248.6432),
}


def rows(d6, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (104.48264, 2.0, 1.834),  # 1
        (49.9263, 15.38, None),
        (-429.10976, 2.0, 1.712999),
        (112.1686, 4.6, None),
        (81.09217, 8.0, 1.728251),  # 5
        (807.26338, d6, None),
        (INF, 6.0, 1.712999),
        (-155.5925, 0.3, None),
        (81.20685, 5.0, 1.516798),
        (302.33825, 25.88, None),  # 10
        (INF, 5.35, None),
        (-56.80327, 5.5, 1.717359),
        (238.43487, 7.6, None),
        (-167.34231, 5.0, 1.712999),
        (-66.76728, 0.3, None),  # 15
        (-1070.56266, 8.0, 1.563839),
        (-67.37806, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5644435A/embodiment-1")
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
