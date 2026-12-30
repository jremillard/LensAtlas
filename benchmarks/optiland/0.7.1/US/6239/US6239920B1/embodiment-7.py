"""Zoom lens, 9 elements, 4.8 to 13 mm, f/4.9. Optiland 0.7.1.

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
    1: (1.454, 9.31, 4.498, 1.008, 7.67609),
    2: (6.885, 3.879, 2.608, 2.898, 7.621455),
    3: (9.51, 1.254, 1.159, 4.347, 7.531602),
}


def rows(d6, d11, d14, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (42.77, 0.9663, 1.81263),  # 1
        (18.467, 1.837, None),
        (45.315, 3.279, 1.62555),
        (-55.459, 0.2, None),
        (16.936, 2.847, 1.77621),  # 5
        (47.878, d6, None),
        (30.068, 0.682, 1.8393),
        (4.87, 2.345, None),
        (-11.364, 0.733, 1.71615),
        (8.444, 2.486, 1.85505),  # 10
        (-32.46, d11, None),
        (INF, 1.68, None),
        (34.147, 2.1, 1.71615),
        (-33.992, d14, None),
        (11.089, 1.107, 1.85505),  # 15
        (4.889, 3.634, 1.62555),
        (-12.453, d17, None),
        (INF, 4.21, 1.51872),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6239920B1/embodiment-7")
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
