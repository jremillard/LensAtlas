"""Zoom lens, 8 elements, 28.9 to 77.6 mm, f/3.7 to 4.9. Optiland 0.7.1.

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

POSITIONS = {  # d8, d16
    1: (47.38, 43.996717),
    2: (16.12, 62.902413),
    3: (3.22, 83.856175),
}


def rows(d8, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (316.353, 3.45, 1.66755),  # 1
        (-437.002, 0.15, None),
        (135.689, 1.93, 1.834),
        (24.315, 7.18, None),
        (472.971, 1.6, 1.7725),  # 5
        (43.829, 3.02, None),
        (38.031, 4.91, 1.80518),
        (224.796, d8, None),
        (45.404, 4.18, 1.72),
        (-116.446, 0.1, None),  # 10
        (20.504, 5.02, 1.51821),
        (108.596, 0.95, None),
        (-220.216, 8.59, 1.80518),
        (18.632, 3.3, None),
        (151.515, 3.19, 1.57501),  # 15
        (-35.208, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5331464A/example-2")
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
