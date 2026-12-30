"""Zoom lens, 11 elements, 9.27 to 26.189 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.46  # no value depends on it

POSITIONS = {  # d6, d10, d14, d30
    1: (1.0, 0.8, 14.064, 0.124289),
    2: (8.08, 2.2, 5.583, 0.124474),
    3: (13.764, 0.8, 1.3, 0.124148),
}


def rows(d6, d10, d14, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (77.782, 1.6, 1.80518),  # 1
        (37.0785, 0.99, None),
        (74.8028, 3.0, 1.60311),
        (-98.6417, 0.15, None),
        (20.809, 4.0, 1.60311),  # 5
        (122.4832, d6, None),
        (49.8333, 0.9, 1.7725),
        (9.842, 2.5, None),
        (-16.3061, 0.9, 1.60311),
        (43.2092, d10, None),  # 10
        (27.1559, 2.0, 1.84666),
        (-41.693, 0.17, None),
        (-26.1382, 0.9, 1.60311),
        (INF, d14, None),
        (INF, 1.6, None),  # 15
        (16.9848, 2.8, 1.72342),
        (-32.501, 0.36, None),
        (-12.3173, 6.2, 1.80518),
        (22.4004, 0.52, None),
        (-927.7583, 2.6, 1.60311),  # 20
        (-12.9126, 0.15, None),
        (21.14, 3.2, 1.60311),
        (-21.14, 13.1, None),
        (INF, 1.0, 1.51633),
        (INF, 4.8, 1.54771),  # 25
        (INF, 1.0, None),
        (INF, 0.7, 1.51633),
        (INF, 0.31, None),
        (INF, 0.6, 1.48749),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4969721A/embodiment-12")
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
print(json.dumps(out))
