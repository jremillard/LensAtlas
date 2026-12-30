"""Zoom lens, 12 elements, 0.59 to 1.637 mm, f/1.2. Optiland 0.7.1.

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
    1: (0.046, 1.055, 0.578, 0.6912819),
    2: (0.584, 0.748, 0.348, 0.6914773),
    3: (0.907, 0.194, 0.578, 0.6922968),
}


def rows(d6, d11, d13, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (6.397, 0.106, 1.805),  # 1
        (1.968, 0.143, None),
        (2.585, 0.304, 1.603),
        (-13.656, 0.006, None),
        (1.7, 0.36, 1.651),  # 5
        (-70.268, d6, None),
        (INF, 0.059, 1.713),
        (0.836, 0.165, None),
        (-2.795, 0.056, 1.643),
        (0.897, 0.149, 1.847),  # 10
        (2.697, d11, None),
        (2.132, 0.137, 1.62),
        (INF, d13, None),
        (INF, 0.155, None),
        (1.39, 0.186, 1.62),  # 15
        (-13.812, 0.006, None),
        (0.923, 0.146, 1.62),
        (2.2, 0.205, None),
        (-1.48, 0.233, 1.847),
        (0.967, 0.168, None),  # 20
        (5.158, 0.174, 1.713),
        (-0.923, 0.006, None),
        (0.886, 0.124, 1.67),
        (5.172, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4261648A/table-iii")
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
