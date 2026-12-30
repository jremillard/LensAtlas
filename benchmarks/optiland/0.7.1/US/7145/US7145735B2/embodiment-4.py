"""Macro lens, 14 elements, 180 mm, f/3.6. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d13, d18, d19, d24, d29
    1: (INF, 0.33, 18.34, 35.25, 14.81, 67.582),
    2: (414.85, 8.76, 9.91, 19.76, 30.3, 67.582),
    3: (240.13, 17.17, 1.5, 12.25, 37.81, 67.582),
}


def rows(d13, d18, d19, d24, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (279.106, 6.0, 1.51633),  # 1
        (-99.049, 0.2, None),
        (93.658, 4.96, 1.497),
        (-979.683, 2.15, None),
        (-119.311, 2.7, 1.834),  # 5
        (523.655, 0.2, None),
        (93.917, 4.5, 1.497),
        (3660.587, 22.1, None),
        (57.65, 2.5, 1.84666),
        (38.307, 0.51, None),  # 10
        (42.158, 5.76, 1.60311),
        (-236.071, 2.0, None),
        (INF, d13, None),
        (-421.078, 1.8, 1.83481),
        (33.076, 4.03, None),  # 15
        (-69.51, 1.6, 1.66672),
        (31.362, 4.65, 1.84666),
        (-866.687, d18, None),
        (INF, d19, None),
        (-104.897, 2.8, 1.7725),  # 20
        (-77.003, 0.15, None),
        (189.551, 6.0, 1.713),
        (-36.758, 2.0, 1.60342),
        (-304.941, d24, None),
        (INF, 11.36, None),  # 25
        (-52.559, 3.0, 1.84666),
        (-83.498, 0.15, None),
        (102.587, 4.0, 1.713),
        (292.027, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7145735B2/embodiment-4")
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
out["bf_2"] = focus(lens)
out["m2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_3"] = focus(lens)
out["m3"] = magnification(lens)
print(json.dumps(out))
