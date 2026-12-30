"""Zoom lens, 16 elements, 10.3 to 58.2 mm, f/1.65 to 2.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 0.51  # no value depends on it

POSITIONS = {  # d5, d10, d12, d31
    1: (1.0, 20.064, 5.203, 11.77441),
    2: (12.804, 7.229, 6.234, 11.77392),
    3: (20.167, 4.6, 1.5, 11.77526),
}


def rows(d5, d10, d12, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (111.20366, 1.3, 1.80518),  # 1
        (34.69813, 4.8, 1.5168),
        (-69.93388, 0.1, None),
        (26.52133, 3.0, 1.713),
        (96.1949, d5, None),  # 5
        (202.84511, 0.9, 1.7725),
        (12.78211, 2.6, None),
        (-15.66182, 0.8, 1.713),
        (14.53013, 2.8, 1.80518),
        (-63.86742, d10, None),  # 10
        (-24.06913, 0.9, 1.80518),
        (-566.25558, d12, None),
        (377.60215, 3.0, 1.67),
        (-25.74103, 0.1, None),
        (39.8031, 3.0, 1.691),  # 15
        (-87.87264, 0.2, None),
        (INF, 5.0, 1.5168),
        (INF, 1.5, None),
        (INF, 2.5, None),
        (27.75761, 2.8, 1.713),  # 20
        (69.57175, 2.1, None),
        (-22.49059, 0.8, 1.80518),
        (-275.59825, 7.7, None),
        (259.9712, 3.0, 1.713),
        (-27.86643, 0.29, None),  # 25
        (28.93603, 0.95, 1.80518),
        (13.76125, 3.19, None),
        (18.41933, 3.3, 1.72),
        (-137.38927, 4.0, None),
        (INF, 5.5, 1.5168),  # 30
        (INF, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4824226A/embodiment-8")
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
