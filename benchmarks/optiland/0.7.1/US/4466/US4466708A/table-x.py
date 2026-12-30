"""Zoom lens, 10 elements, 82.7 to 193.7 mm. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d17
    1: (8.26, 53.4, 70.06552),
    2: (22.7, 28.5, 69.99117),
    3: (29.6, 0.687, 69.84159),
}


def rows(d5, d10, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (66.44, 3.0, 1.785),  # 1
        (43.22, 8.1, 1.517),
        (203.2, 0.1, None),
        (80.51, 6.0, 1.517),
        (-580.67, d5, None),  # 5
        (114.92, 2.0, 1.773),
        (58.85, 3.02, None),
        (-78.6, 2.0, 1.743),
        (23.35, 5.05, 1.805),
        (66.13, d10, None),  # 10
        (29.27, 8.5, 1.569),
        (-27.35, 1.5, 1.785),
        (-205.3, 15.4, None),
        (225.27, 3.6, 1.805),
        (-36.08, 4.93, None),  # 15
        (-21.59, 1.5, 1.699),
        (-313.89, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4466708A/table-x")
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
