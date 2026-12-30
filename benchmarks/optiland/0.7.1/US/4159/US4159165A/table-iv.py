"""Zoom lens, 10 elements, 24.5 to 47.5 mm, f/3.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d19
    1: (28.03, 39.04203),
    2: (0.1, 58.41758),
}


def rows(d8, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (138.914, 4.31, 1.723),  # 1
        (1344.1, 0.2, None),
        (81.344, 3.49, 1.743),
        (23.258, 9.96, None),
        (243.411, 2.5, 1.773),  # 5
        (24.659, 3.98, None),
        (28.163, 4.0, 1.699),
        (115.448, d8, None),
        (57.556, 5.0, 1.589),
        (-17.206, 7.8, 1.805),  # 10
        (-31.637, 1.0, None),
        (19.584, 3.5, 1.673),
        (158.949, 0.61, None),
        (-133.809, 4.57, 1.805),
        (23.426, 1.65, None),  # 15
        (57.142, 2.97, 1.805),
        (25.594, 1.67, None),
        (504.434, 3.7, 1.67),
        (-25.54, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4159165A/table-iv")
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
print(json.dumps(out))
