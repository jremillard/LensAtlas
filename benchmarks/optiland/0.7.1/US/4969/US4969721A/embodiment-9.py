"""Zoom lens, 11 elements, 9.27 to 26.19 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.46  # no value depends on it

POSITIONS = {  # d6, d11, d13, d29
    1: (1.0, 0.6, 14.157, 0.119792),
    2: (8.306, 2.0, 5.451, 0.119765),
    3: (13.857, 0.6, 1.3, 0.119584),
}


def rows(d6, d11, d13, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (58.6227, 1.6, 1.84666),  # 1
        (32.7895, 0.08, None),
        (34.0236, 3.6, 1.60311),
        (-297.1367, 0.15, None),
        (27.3864, 2.9, 1.6968),  # 5
        (126.4442, d6, None),
        (94.1624, 0.9, 1.834),
        (9.3506, 2.5, None),
        (-13.1959, 0.9, 1.7432),
        (13.1959, 2.2, 1.84666),  # 10
        (-93.2143, d11, None),
        (47.9385, 1.6, 1.834),
        (-98.2098, d13, None),
        (INF, 1.6, None),
        (13.8613, 2.8, 1.70154),  # 15
        (-68.4776, 0.46, None),
        (-13.7738, 6.0, 1.80518),
        (20.9102, 0.38, None),
        (54.9426, 2.8, 1.6968),
        (-14.9352, 0.15, None),  # 20
        (31.3077, 2.5, 1.6968),
        (-31.3077, 13.1, None),
        (INF, 1.0, 1.51633),
        (INF, 4.8, 1.54771),
        (INF, 1.0, None),  # 25
        (INF, 0.7, 1.51633),
        (INF, 0.31, None),
        (INF, 0.6, 1.48749),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4969721A/embodiment-9")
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
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
print(json.dumps(out))
