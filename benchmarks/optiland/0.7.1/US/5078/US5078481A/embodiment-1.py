"""Zoom lens, 11 elements, 36.2 to 136 mm, f/3.6 to 8.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d20, d22
    1: (21.3, 7.91, 0.57, 8.484075),
    2: (8.47, 1.59, 30.65, 13.520479),
    3: (0.98, 0.31, 64.74, 20.593158),
}


def rows(d4, d14, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (-86.73, 1.75, 1.83481),  # 1
        (27.35, 2.45, None),
        (30.71, 4.06, 1.74077),
        (435.93, d4, None),
        (37.35, 3.68, 1.51633),  # 5
        (-82.08, 0.2, None),
        (26.27, 6.47, 1.58267),
        (-26.69, 1.61, 1.84666),
        (145.91, 3.67, None),
        (INF, 2.72, None),  # 10
        (49.89, 1.33, 1.834),
        (22.45, 0.56, None),
        (35.92, 2.26, 1.68893),
        (-66.58, d14, None),
        (133.06, 2.27, 1.58144),  # 15
        (-35.97, 0.2, None),
        (116.48, 1.3, 1.834),
        (36.81, 6.38, None),
        (-13.61, 1.5, 1.60311),
        (-3844.91, d20, None),  # 20
        (163.31, 4.83, 1.60311),
        (-106.34, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5078481A/embodiment-1")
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
