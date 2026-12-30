"""Camera lens, 8 elements, 99.99 mm, f/2. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d7, d9
    1: (INF, 10.31, 23.01),
    2: (5069.2, 12.47, 20.85),
    3: (873.87, 24.54, 8.78),
}


def rows(d7, d9):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (106.35, 6.71, 1.618),  # 1
        (-1667.09, 0.2, None),
        (49.369, 6.02, 1.618),
        (90.156, 0.2, None),
        (29.291, 6.51, 1.744),  # 5
        (40.491, 2.32, 1.80518),
        (22.62, d7, None),
        (959.428, 2.02, 1.48749),
        (43.102, d9, None),
        (-31.835, 1.92, 1.71736),  # 10
        (138.512, 5.5, 1.70154),
        (-36.119, 5.9, None),
        (98.102, 4.75, 1.7859),
        (-141.43, 51.083482, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6317275B1/embodiment-6")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
