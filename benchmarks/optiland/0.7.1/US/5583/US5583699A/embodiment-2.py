"""Zoom lens, 11 elements, 1 to 11.41 mm, f/1.85 to 1.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d16, d21, d23
    1: (0.19, 6.45, 1.94, 1.02, 0.8723245),
    2: (2.63, 4.01, 1.49, 1.47, 0.8713828),
    3: (6.0, 0.65, 1.41, 1.54, 0.8724404),
}


def rows(d5, d11, d16, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (12.8564, 0.3061, 1.84666),  # 1
        (7.2757, 2.061, 1.51633),
        (-58.298, 0.0408, None),
        (6.2666, 1.1215, 1.6968),
        (16.719, d5, None),  # 5
        (17.3934, 0.1633, 1.7725),
        (1.6562, 0.8526, None),
        (-5.6964, 0.1429, 1.6968),
        (2.765, 0.2205, None),
        (2.9381, 0.4612, 1.84666),  # 10
        (13.0142, d11, None),
        (INF, 0.3673, None),
        (5.1418, 0.6262, 1.6968),
        (-5.9596, 0.2272, None),
        (-3.0337, 0.2041, 1.68893),  # 15
        (-4.4716, d16, None),
        (6.7044, 0.1633, 1.78472),
        (2.1807, 0.5904, 1.51633),
        (-8.6645, 0.0306, None),
        (3.7745, 0.6083, 1.51633),  # 20
        (-12.8287, d21, None),
        (INF, 1.0204, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5583699A/embodiment-2")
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
