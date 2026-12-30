"""Zoom lens, 9 elements, 24.5 to 47 mm, f/3.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d17
    1: (25.302, 40.086843),
    2: (0.63, 60.218683),
}


def rows(d8, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (138.914, 4.311, 1.723),  # 1
        (5555.863, 0.1, None),
        (81.344, 3.494, 1.743),
        (19.449, 9.955, None),
        (243.412, 2.5, 1.62),  # 5
        (28.774, 3.383, None),
        (28.163, 4.0, 1.757),
        (59.412, d8, None),
        (45.909, 11.122, 1.582),
        (-19.127, 2.1, 1.785),  # 10
        (-45.507, 2.0, None),
        (19.705, 3.5, 1.593),
        (144.587, 1.814, None),
        (-226.943, 4.305, 1.785),
        (19.181, 2.922, None),  # 15
        (158.438, 2.193, 1.804),
        (-35.46, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4159165A/table-i")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
