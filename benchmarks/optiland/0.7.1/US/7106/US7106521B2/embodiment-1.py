"""Zoom lens, 9 elements, 6.45 to 12.34 mm, f/3.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.32  # no value depends on it

POSITIONS = {  # d3, d8, d15, d17, d19
    1: (0.6, 7.31, 1.72, 3.44, 1.391244),
    2: (3.66, 4.26, 1.67, 3.49, 1.395156),
    3: (6.72, 1.2, 2.09, 3.07, 1.391059),
}


def rows(d3, d8, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (15.46, 3.32, 1.7725),  # 1
        (-89.443, 0.7, 1.84666),
        (89.443, d3, None),
        (73.028, 0.5, 1.84666),
        (5.608, 1.68, None),  # 5
        (-18.288, 0.5, 1.60311),
        (5.705, 2.4, 1.84666),
        (-57.038, d8, None),
        (INF, 1.0, None),
        (5.56, 2.31, 1.83481),  # 10
        (-13.475, 0.21, None),
        (-6.581, 1.2, 1.84666),
        (6.581, 0.45, None),
        (-49.247, 1.45, 1.804),
        (-5.92, d15, None),  # 15
        (10.774, 1.14, 1.7725),
        (35.333, d17, None),
        (INF, 2.21, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7106521B2/embodiment-1")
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
