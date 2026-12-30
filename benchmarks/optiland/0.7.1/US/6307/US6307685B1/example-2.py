"""Zoom lens, 10 elements, 6.7 to 18.9 mm, f/2.8 to 3.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.34  # no value depends on it

POSITIONS = {  # d5, d11, d19, d25
    1: (1.6, 14.42, 4.14, 4.98164),
    2: (6.82, 8.34, 5.0, 4.963589),
    3: (11.4, 3.39, 5.37, 4.93407),
}


def rows(d5, d11, d19, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (47.929, 1.0, 1.80518),  # 1
        (24.485, 4.8, 1.62299),
        (-167.219, 0.2, None),
        (18.516, 2.7, 1.62299),
        (37.352, d5, None),  # 5
        (86.556, 0.6, 1.7725),
        (7.25, 2.9, None),
        (-87.71, 0.6, 1.7725),
        (8.429, 0.5, None),
        (8.874, 2.2, 1.84666),  # 10
        (70.329, d11, None),
        (6.933, 2.2, 1.744),
        (-29.15, 0.5, None),
        (-10.96, 0.8, 1.80518),
        (8.084, 0.9, None),  # 15
        (165.105, 2.0, 1.72916),
        (-11.338, 0.2, None),
        (22.88, 1.9, 1.72916),
        (-22.88, d19, None),
        (INF, 1.0, 1.52),  # 20
        (INF, 0.0, None),
        (INF, 1.89, 1.5488),
        (INF, 0.2, None),
        (INF, 0.75, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6307685B1/example-2")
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
