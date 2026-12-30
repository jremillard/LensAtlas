"""Zoom lens, 12 elements, 1 to 2.85 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d11, d13, d25
    1: (0.2, 1.63, 0.25, 0.38, 0.556422),
    2: (0.89, 0.93, 0.53, 0.09, 0.559921),
    3: (1.31, 0.51, 0.25, 0.38, 0.560519),
}


def rows(d5, d10, d11, d13, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (7.615, 0.13, 1.80518),  # 1
        (3.188, 0.72, 1.51633),
        (-8.099, 0.02, None),
        (2.541, 0.46, 1.63854),
        (14.562, d5, None),  # 5
        (-25.618, 0.11, 1.6968),
        (1.204, 0.28, None),
        (-1.52, 0.09, 1.49831),
        (1.52, 0.19, 1.84666),
        (4.081, d10, None),  # 10
        (INF, d11, None),
        (7.405, 0.19, 1.65844),
        (-3.567, d13, None),
        (1.529, 0.32, 1.65844),
        (-6.052, 0.03, None),  # 15
        (-3.108, 0.11, 1.7552),
        (5.376, 0.72, None),
        (13.951, 0.11, 1.80518),
        (1.582, 0.07, None),
        (2.914, 0.29, 1.60311),  # 20
        (-2.451, 0.02, None),
        (1.65, 0.3, 1.713),
        (-24.491, 0.22, None),
        (INF, 0.59, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4854684A/example-2")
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
