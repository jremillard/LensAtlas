"""Zoom lens, 7 elements, 12.3 to 29.4 mm, f/3 to 4.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.62  # no value depends on it

POSITIONS = {  # d6, d13, d15
    1: (30.531, 0.01, 14.90799),
    2: (16.921, 3.906, 14.90794),
    3: (1.9, 14.184, 14.90762),
}


def rows(d6, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (30.507, 1.6, 1.713),  # 1
        (12.425, 4.0, None),
        (-135.711, 1.6, 1.713),
        (20.515, 1.2, None),
        (18.087, 3.4, 1.70055),  # 5
        (137.785, d6, None),
        (INF, 1.0, None),
        (13.383, 3.3, 1.72),
        (-41.02, 2.0, None),
        (-16.304, 3.8, 1.7552),  # 10
        (12.922, 1.2, None),
        (26.506, 3.9, 1.781),
        (-17.226, d13, None),
        (INF, 15.168, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4993814A/embodiment-11")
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
