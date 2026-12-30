"""Zoom lens, 13 elements, 29 to 82 mm, f/4.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d22, d23, d26
    1: (42.9738, 0.5714, 3.1, 36.501503),
    2: (15.6183, 7.9314, 10.7935, 36.498813),
    3: (4.8063, 10.5179, 22.558, 36.497355),
    4: (0.8339, 19.1714, 22.558, 36.496903),
}


def rows(d10, d22, d23, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (132.0, 5.11, 1.58913),  # 1
        (624968.0, 0.15, None),
        (75.02, 1.93, 1.804),
        (22.43, 8.73, None),
        (307.82, 5.44, 1.63636),  # 5
        (-60.71, 0.5, None),
        (-52.81, 1.41, 1.816),
        (91.68, 1.83, None),
        (37.72, 2.96, 1.84666),
        (68.46, d10, None),  # 10
        (49.93, 3.6, 1.6516),
        (-596.25, 1.94, None),
        (INF, 0.5, None),
        (27.79, 3.88, 1.6516),
        (75.08, 0.15, None),  # 15
        (27.17, 4.03, 1.6516),
        (79.63, 1.17, None),
        (-4531.89, 3.42, 1.84666),
        (-90.47, 1.5, 1.80518),
        (17.28, 3.09, None),  # 20
        (109.23, 3.3, 1.7495),
        (-53.17, d22, None),
        (INF, d23, None),
        (-45.6, 1.3, 1.816),
        (-673.74, 4.03, 1.58144),  # 25
        (-37.43, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4705363A/lens-data-1")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
