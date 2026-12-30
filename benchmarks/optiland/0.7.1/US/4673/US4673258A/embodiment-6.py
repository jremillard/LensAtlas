"""Zoom lens, 10 elements, 102 to 195 mm, f/4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10, d16, d20
    1: (3.0, 33.889, 27.239, 36.486566),
    2: (34.772, 14.99, 13.816, 49.910417),
    3: (59.078, 3.5, 1.0, 62.7269),
}


def rows(d6, d10, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (78.801, 2.0, 1.84666),  # 1
        (54.645, 1.0, None),
        (54.738, 5.0, 1.618),
        (564.477, 0.2, None),
        (60.158, 2.5, 1.618),  # 5
        (82.984, d6, None),
        (-75.163, 1.5, 1.6172),
        (66.699, 0.624, None),
        (82.014, 2.0, 1.80518),
        (376.944, d10, None),  # 10
        (-8042.456, 2.2, 1.60311),
        (-102.911, 0.15, None),
        (69.355, 4.2, 1.5168),
        (-29.947, 0.5, None),
        (-29.148, 1.1, 1.80518),  # 15
        (-49.778, d16, None),
        (-175.427, 3.104, 1.70055),
        (-32.925, 0.689, None),
        (-30.754, 1.8, 1.7545),
        (53.683, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4673258A/embodiment-6")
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
