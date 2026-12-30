"""Zoom lens, 8 elements, 20.3 to 9.2 mm, f/1.75 to 1.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d9, d17, d19
    1: (11.334, 2.6, 1.5, 2.0, 1.863655),
    2: (5.601, 8.33, 1.415, 2.085, 1.864195),
    3: (1.0, 12.934, 1.866, 1.634, 1.863301),
}


def rows(d4, d8, d9, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (25.598, 1.2, 1.80518),  # 1
        (16.831, 1.1, None),
        (21.347, 4.2, 1.713),
        (-73.662, d4, None),
        (-60.811, 1.0, 1.713),  # 5
        (8.651, 1.9, None),
        (8.457, 2.2, 1.84666),
        (9.546, d8, None),
        (INF, d9, None),
        (9.944, 3.9, 1.78831),  # 10
        (-23.192, 1.6, None),
        (-10.234, 4.0, 1.80518),
        (11.457, 0.9, None),
        (70.576, 2.7, 1.7725),
        (-13.77, 0.1, None),  # 15
        (12.779, 3.3, 1.7725),
        (231.473, d17, None),
        (INF, 8.6, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4984876A/embodiment-20")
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
