"""Camera lens, 9 elements, 200.02 mm, f/2.9. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d7, d10
    1: (INF, 12.48, 46.6),
    2: (8116.6, 16.88, 42.2),
    3: (1143.7, 49.98, 9.09),
}


def rows(d7, d10):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (289.585, 9.91, 1.618),  # 1
        (-615.872, 0.2, None),
        (95.402, 9.28, 1.618),
        (167.703, 0.2, None),
        (55.448, 11.47, 1.804),  # 5
        (99.24, 4.5, 1.69895),
        (41.359, d7, None),
        (-2728.426, 4.63, 1.80518),
        (-383.573, 4.0, 1.48749),
        (84.727, d10, None),  # 10
        (-105.821, 5.0, 1.71736),
        (89.702, 13.0, 1.6968),
        (-128.014, 30.0, None),
        (240.43, 11.0, 1.8061),
        (-240.43, 94.110732, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6317275B1/embodiment-5")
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
