"""Zoom lens, 17 elements, 36.13 to 131.5 mm, f/4.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d21, d29, d33
    1: (0.9, 17.5, 9.448, 5.798, 38.0736),
    2: (12.948, 8.784, 4.547, 19.354, 38.122571),
    3: (23.897, 1.2, 0.7, 30.6, 38.122304),
}


def rows(d5, d14, d21, d29, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (84.2365, 1.94, 1.80518),  # 1
        (47.003, 5.6, 1.60311),
        (-454.5803, 0.15, None),
        (30.5231, 4.3, 1.497),
        (54.2094, d5, None),  # 5
        (60.373, 1.1, 1.834),
        (15.8032, 4.65, None),
        (-70.4976, 0.95, 1.762),
        (45.7727, 0.13, None),
        (26.9711, 2.9, 1.84666),  # 10
        (-102.1689, 1.682, None),
        (-31.2134, 0.95, 1.83481),
        (26.8934, 2.1, 1.80518),
        (556.1993, d14, None),
        (INF, 1.1, None),  # 15
        (58.6648, 2.38, 1.7432),
        (-62.501, 0.15, None),
        (26.2428, 2.48, 1.48749),
        (-690.2536, 0.545, None),
        (-53.1483, 1.21, 1.80518),  # 20
        (145.6139, d21, None),
        (73.8675, 2.46, 1.58921),
        (-71.981, 0.55, None),
        (38.0904, 2.0, 1.80518),
        (19.1097, 2.1, None),  # 25
        (69.7929, 2.32, 1.48749),
        (-72.5331, 0.15, None),
        (17.6935, 2.64, 1.7552),
        (18.2941, d29, None),
        (-1203.303, 3.75, 1.56637),  # 30
        (-33.3279, 1.15, None),
        (-28.6517, 1.43, 1.8061),
        (-93.0031, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5241420A/embodiment-2")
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
