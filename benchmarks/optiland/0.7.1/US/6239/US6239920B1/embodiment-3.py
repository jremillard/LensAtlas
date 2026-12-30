"""Zoom lens, 9 elements, 4.8 to 13 mm, f/5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.24  # no value depends on it

POSITIONS = {  # d6, d11, d14, d17, d19
    1: (1.462, 9.322, 4.506, 1.0, 7.720944),
    2: (6.682, 4.102, 2.71, 2.795, 7.701394),
    3: (9.239, 1.545, 1.398, 4.108, 7.668562),
}


def rows(d6, d11, d14, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (42.379, 0.974, 1.81263),  # 1
        (18.742, 1.841, None),
        (45.699, 3.285, 1.62555),
        (-59.599, 0.2, None),
        (16.723, 2.856, 1.77621),  # 5
        (52.095, d6, None),
        (31.91, 0.689, 1.8393),
        (4.831, 2.341, None),
        (-11.559, 0.731, 1.71615),
        (8.628, 2.49, 1.85505),  # 10
        (-35.0127, d11, None),
        (INF, 1.68, None),
        (31.521, 2.107, 1.71615),
        (-37.07, d14, None),
        (11.001, 1.105, 1.85505),  # 15
        (4.875, 3.638, 1.62555),
        (-12.496, d17, None),
        (INF, 4.21, 1.51872),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6239920B1/embodiment-3")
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
