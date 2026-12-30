"""Zoom lens, 10 elements, 9.27 to 26.19 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d9, d11, d27
    1: (1.0, 0.6, 15.111, 0.124126),
    2: (8.701, 2.0, 6.01, 0.124127),
    3: (14.811, 0.6, 1.3, 0.124122),
}


def rows(d4, d9, d11, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (23.6472, 1.6, 1.80518),  # 1
        (16.7013, 0.28, None),
        (17.5352, 5.8, 1.6968),
        (907.2892, d4, None),
        (120.0459, 0.9, 1.8061),  # 5
        (9.1514, 2.4, None),
        (-17.6886, 0.9, 1.62374),
        (12.0419, 2.1, 1.80518),
        (86.2931, d9, None),
        (36.4059, 1.6, 1.80518),  # 10
        (-195.7855, d11, None),
        (INF, 1.6, None),
        (21.5363, 2.8, 1.7495),
        (-21.5363, 0.28, None),
        (-10.8515, 6.2, 1.80518),  # 15
        (28.8749, 0.32, None),
        (114.8081, 3.1, 1.60311),
        (-12.0037, 0.15, None),
        (31.5718, 2.7, 1.60311),
        (-25.3377, 13.15, None),  # 20
        (INF, 1.0, 1.51633),
        (INF, 4.8, 1.54771),
        (INF, 1.0, None),
        (INF, 0.7, 1.51633),
        (INF, 0.31, None),  # 25
        (INF, 0.6, 1.48749),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4969721A/embodiment-10")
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
print(json.dumps(out))
