"""Zoom lens, 6 elements, 13.3 to 25.5 mm, f/2.86 to 3.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.67  # no value depends on it

POSITIONS = {  # d4, d11, d13
    1: (21.246, 0.01, 9.919685),
    2: (12.855, 2.607, 9.920151),
    3: (2.8, 8.575, 9.919839),
}


def rows(d4, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (51.293, 1.6, 1.713),  # 1
        (10.94, 4.0, None),
        (11.659, 2.6, 1.80518),
        (13.404, d4, None),
        (INF, 1.0, None),  # 5
        (12.289, 3.2, 1.781),
        (-27.792, 2.0, None),
        (-12.228, 3.7, 1.7552),
        (11.756, 1.2, None),
        (24.831, 3.7, 1.7725),  # 10
        (-15.078, d11, None),
        (INF, 15.168, 1.5168),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4993814A/embodiment-2")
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
