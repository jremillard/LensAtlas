"""Zoom lens, 17 elements, 89 to 176 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d15, d18, d28
    1: (0.5, 25.786, 14.054, 38.71259),
    2: (23.824, 14.082, 2.435, 38.30006),
    3: (35.146, 1.955, 3.241, 37.79917),
}


def rows(d10, d15, d18, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (149.31, 3.5, 1.805),  # 1
        (107.429, 7.3, 1.639),
        (-2049.682, 0.3, None),
        (83.806, 3.5, 1.805),
        (56.142, 10.5, 1.487),  # 5
        (-1643.263, 1.7, None),
        (-218.64, 3.0, 1.773),
        (1561.668, 2.1, None),
        (-340.717, 4.0, 1.757),
        (-151.315, d10, None),  # 10
        (-166.461, 2.0, 1.569),
        (47.339, 4.7, None),
        (-61.492, 2.0, 1.62),
        (40.353, 4.8, 1.728),
        (-2054.72, d15, None),  # 15
        (430.672, 6.5, 1.487),
        (-37.183, 2.0, 1.805),
        (-59.066, d18, None),
        (81.384, 3.87, 1.487),
        (-187.53, 0.3, None),  # 20
        (29.707, 8.112, 1.487),
        (304.826, 2.0, 1.664),
        (58.333, 39.309, None),
        (-20.933, 1.6, 1.834),
        (65.666, 7.0, 1.487),  # 25
        (-33.525, 0.267, None),
        (68.486, 4.5, 1.805),
        (-189.489, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4145115A/table-vii")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_a"] = focal_length(build(table[0:3]))
out["f_b"] = focal_length(build(table[3:6]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
