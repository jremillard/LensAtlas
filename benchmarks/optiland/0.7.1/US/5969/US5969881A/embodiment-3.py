"""Zoom lens, 8 elements, 28.6 to 55 mm, f/4.1 to 5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (23.803, 35.997961),
    2: (10.264, 43.926911),
    3: (1.0, 54.359909),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (41.891, 1.1, 1.66998),  # 1
        (17.973, 5.945, None),
        (-189.501, 1.1, 1.744),
        (32.039, 1.973, None),
        (27.926, 2.936, 1.71736),  # 5
        (328.874, d6, None),
        (INF, 0.1, None),
        (31.338, 1.805, 1.6968),
        (-312.039, 0.101, None),
        (14.569, 3.438, 1.60311),  # 10
        (40.719, 0.371, None),
        (375.14, 6.0, 1.807),
        (12.883, 1.112, None),
        (40.741, 5.627, 1.60311),
        (-12.4, 1.04, 1.6398),  # 15
        (-31.443, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5969881A/embodiment-3")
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
