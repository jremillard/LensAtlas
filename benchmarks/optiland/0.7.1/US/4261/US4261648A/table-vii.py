"""Zoom lens, 12 elements, 0.591 to 1.634 mm, f/1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.03  # no value depends on it

POSITIONS = {  # d6, d11, d13, d24
    1: (0.049, 1.03, 0.581, 0.6861821),
    2: (0.588, 0.725, 0.348, 0.6859685),
    3: (0.91, 0.179, 0.571, 0.6861059),
}


def rows(d6, d11, d13, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (6.761, 0.106, 1.805),  # 1
        (2.046, 0.155, None),
        (2.744, 0.304, 1.62),
        (-17.711, 0.006, None),
        (1.816, 0.373, 1.72),  # 5
        (-311.112, d6, None),
        (-72.727, 0.059, 1.713),
        (0.821, 0.165, None),
        (-2.394, 0.056, 1.589),
        (0.913, 0.149, 1.805),  # 10
        (2.835, d11, None),
        (2.09, 0.137, 1.517),
        (-11.604, d13, None),
        (INF, 0.28, None),
        (1.076, 0.196, 1.62),  # 15
        (INF, 0.006, None),
        (0.752, 0.149, 1.62),
        (1.305, 0.155, None),
        (-1.886, 0.146, 1.847),
        (0.802, 0.18, None),  # 20
        (INF, 0.146, 1.72),
        (-0.974, 0.006, None),
        (0.974, 0.146, 1.72),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4261648A/table-vii")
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
out["f_II"] = None  # this program cannot calculate it
print(json.dumps(out))
