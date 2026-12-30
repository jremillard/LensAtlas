"""Zoom lens, 17 elements, 36 to 195 mm, f/3.6 to 4.6. Optiland 0.7.1.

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

POSITIONS = {  # d5, d15, d21, d30
    1: (1.0, 25.941, 12.0, 57.71771),
    2: (24.47, 11.902, 2.57, 81.18119),
    3: (34.847, 1.5, 2.595, 91.54896),
}


def rows(d5, d15, d21, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (139.897, 2.0, 1.84666),  # 1
        (59.231, 8.0, 1.618),
        (-698.391, 0.1, None),
        (53.334, 4.6, 1.7545),
        (192.21, d5, None),  # 5
        (69.484, 1.2, 1.7725),
        (17.324, 6.2, None),
        (-71.332, 3.3, 1.75),
        (-24.402, 1.0, 1.7545),
        (59.621, 0.1, None),  # 10
        (31.909, 3.3, 1.75),
        (-134.008, 0.8, 1.74),
        (152.542, 3.0, None),
        (-25.1, 1.0, 1.618),
        (-62.615, d15, None),  # 15
        (220.689, 3.0, 1.51823),
        (-51.428, 0.1, None),
        (48.815, 4.6, 1.51823),
        (-32.041, 0.4, None),
        (-32.066, 1.0, 1.84666),  # 20
        (-194.356, d21, None),
        (52.343, 7.04, 1.65446),
        (-42.545, 1.35, 1.85),
        (-87.512, 10.73, None),
        (-190.415, 3.841, 1.834),  # 25
        (31.51, 3.553, None),
        (-245.549, 5.05, 1.4952),
        (-42.958, 0.1, None),
        (42.437, 3.4, 1.4952),
        (-359.602, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4494828A/embodiment-12")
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
