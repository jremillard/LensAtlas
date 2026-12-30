"""Zoom lens, 9 elements, 22.2 to 9.2 mm, f/1.68 to 1.63. Optiland 0.7.1.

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

POSITIONS = {  # d4, d9, d20
    1: (13.359, 1.5, 0.09984254),
    2: (8.236, 8.319, 0.1002386),
    3: (1.0, 12.31, 0.1004447),
}


def rows(d4, d9, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (26.631, 1.3, 1.84666),  # 1
        (17.079, 1.2, None),
        (18.863, 5.5, 1.713),
        (-142.2, d4, None),
        (30.043, 0.9, 1.78831),  # 5
        (11.402, 2.2, None),
        (-13.585, 0.9, 1.717),
        (16.162, 2.2, 1.80518),
        (-71.183, d9, None),
        (INF, 1.5, None),  # 10
        (-267.072, 1.9, 1.7725),
        (-17.205, 0.1, None),
        (8.284, 3.3, 1.7725),
        (-95.924, 0.35, None),
        (-30.68, 3.5, 1.80518),  # 15
        (6.119, 1.0, None),
        (15.508, 2.6, 1.78831),
        (-21.578, 1.5, None),
        (INF, 8.5, 1.5168),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4984876A/embodiment-33")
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
