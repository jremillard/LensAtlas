"""Zoom lens, 9 elements, 36 to 68 mm, f/3.32 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d21
    1: (23.261, 43.69),
    2: (8.565, 54.61),
    3: (0.386, 66.09),
}


def rows(d8, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (INF, 2.0, 1.52216),  # 1
        (INF, 1.2, None),
        (33.177, 1.7, 1.72),
        (16.693, 7.4, None),
        (-113.68, 1.2, 1.72),  # 5
        (49.947, 0.4, None),
        (28.363, 3.6, 1.75692),
        (130.696, d8, None),
        (37.413, 2.5, 1.62041),
        (-64.669, 0.1, None),  # 10
        (16.727, 4.1, 1.6516),
        (325.097, 1.1, 1.65128),
        (17.0, 2.5, None),
        (INF, 1.5, None),
        (-23.459, 1.4, 1.72825),  # 15
        (-60.009, 0.1, None),
        (139.184, 1.4, 1.72825),
        (21.995, 1.283, None),
        (47.83, 2.6, 1.62004),
        (-23.035, 1.5, None),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5559635A/table-1")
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
