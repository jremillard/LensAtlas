"""Zoom lens, 9 elements, 22.2 to 9.2 mm, f/1.9 to 1.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d9, d10, d18, d20
    1: (12.094, 1.5, 1.5, 2.0, 0.663568),
    2: (6.179, 7.415, 1.603, 1.897, 0.6637264),
    3: (0.8, 12.794, 2.288, 1.212, 0.6638717),
}


def rows(d4, d9, d10, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (27.821, 1.3, 1.84666),  # 1
        (17.042, 1.2, None),
        (19.503, 4.8, 1.713),
        (-90.072, d4, None),
        (41.743, 0.9, 1.78831),  # 5
        (12.21, 2.1, None),
        (-12.39, 0.9, 1.717),
        (15.049, 2.3, 1.80518),
        (-43.586, d9, None),
        (INF, d10, None),  # 10
        (161.125, 2.1, 1.7725),
        (-19.907, 0.1, None),
        (8.02, 2.9, 1.7725),
        (-6231.694, 0.5, None),
        (-42.416, 3.5, 1.80518),  # 15
        (5.752, 1.2, None),
        (16.835, 2.7, 1.78831),
        (-25.029, d18, None),
        (INF, 8.5, 1.5168),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4984876A/embodiment-28")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
