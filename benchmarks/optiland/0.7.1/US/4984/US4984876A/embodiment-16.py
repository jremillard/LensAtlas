"""Zoom lens, 8 elements, 15.8 to 8.2 mm, f/1.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.41  # no value depends on it

POSITIONS = {  # d4, d8, d9, d17, d19
    1: (8.42, 2.5, 1.6, 2.0, 0.132923),
    2: (4.386, 6.534, 1.417, 2.183, 0.132526),
    3: (1.0, 9.919, 1.602, 1.998, 0.132209),
}


def rows(d4, d8, d9, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (21.053, 1.2, 1.84666),  # 1
        (14.706, 1.2, None),
        (17.065, 4.4, 1.713),
        (-102.184, d4, None),
        (-111.124, 0.9, 1.713),  # 5
        (6.982, 1.5, None),
        (6.976, 2.0, 1.846),
        (7.805, d8, None),
        (INF, d9, None),
        (8.831, 3.0, 1.78831),  # 10
        (-27.694, 1.9, None),
        (-8.498, 2.7, 1.84666),
        (12.29, 0.7, None),
        (-1269.454, 3.0, 1.78831),
        (-9.12, 0.1, None),  # 15
        (10.662, 3.1, 1.78831),
        (86.436, d17, None),
        (INF, 8.6, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4984876A/embodiment-16")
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
