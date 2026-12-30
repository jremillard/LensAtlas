"""Zoom lens, 8 elements, 17.8 to 9.2 mm, f/1.61 to 1.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d9, d17, d19
    1: (9.466, 2.6, 1.5, 2.0, 2.119328),
    2: (4.498, 7.569, 1.721, 1.779, 2.119111),
    3: (1.0, 11.067, 2.11, 1.39, 2.118896),
}


def rows(d4, d8, d9, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (23.81, 1.2, 1.80518),  # 1
        (16.129, 1.3, None),
        (22.297, 3.8, 1.713),
        (-65.151, d4, None),
        (-57.191, 1.0, 1.713),  # 5
        (8.421, 1.8, None),
        (8.465, 2.2, 1.84666),
        (9.83, d8, None),
        (INF, d9, None),
        (9.231, 3.6, 1.7725),  # 10
        (-26.549, 1.9, None),
        (-9.52, 2.8, 1.80518),
        (11.086, 0.9, None),
        (158.556, 2.7, 1.7725),
        (-12.13, 0.1, None),  # 15
        (12.569, 3.4, 1.7725),
        (-567.082, d17, None),
        (INF, 8.6, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4984876A/embodiment-19")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
