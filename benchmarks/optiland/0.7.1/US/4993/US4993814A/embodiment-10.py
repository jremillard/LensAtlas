"""Zoom lens, 7 elements, 9.25 to 22 mm, f/3 to 4.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.46  # no value depends on it

POSITIONS = {  # d6, d13, d15
    1: (26.706, 0.01, 14.77787),
    2: (12.359, 4.114, 14.77868),
    3: (2.2, 11.026, 14.77973),
}


def rows(d6, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (27.781, 1.4, 1.713),  # 1
        (10.941, 3.3, None),
        (-987.996, 1.3, 1.713),
        (16.026, 1.2, None),
        (14.563, 3.2, 1.70055),  # 5
        (52.461, d6, None),
        (INF, 1.3, None),
        (11.046, 3.2, 1.72),
        (-27.865, 1.7, None),
        (-11.594, 2.8, 1.7552),  # 10
        (10.875, 1.2, None),
        (25.086, 3.5, 1.781),
        (-12.771, d13, None),
        (INF, 7.6, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4993814A/embodiment-10")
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
