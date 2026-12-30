"""Zoom lens, 7 elements, 12.3 to 29.4 mm, f/3 to 4.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.61  # no value depends on it

POSITIONS = {  # d6, d13, d15
    1: (29.546, 0.01, 13.25645),
    2: (16.405, 3.772, 13.25573),
    3: (1.9, 13.696, 13.2552),
}


def rows(d6, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (26.161, 1.6, 1.713),  # 1
        (12.021, 4.0, None),
        (417.183, 1.6, 1.713),
        (16.776, 1.2, None),
        (15.461, 3.4, 1.70055),  # 5
        (56.353, d6, None),
        (INF, 1.0, None),
        (12.651, 3.3, 1.72),
        (-31.755, 2.0, None),
        (-14.065, 3.8, 1.7552),  # 10
        (12.675, 1.2, None),
        (28.273, 3.9, 1.781),
        (-16.394, d13, None),
        (INF, 15.168, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4993814A/embodiment-12")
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
