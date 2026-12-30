"""Video lens, 13 elements, 1 to 2.95 mm, f/1.85 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d13, d17, d24
    1: (5.19, 0.29, 1.55, 1.044),
    2: (1.43, 0.97, 0.87, 1.7274),
    3: (0.48, 1.65, 0.19, 2.403),
}


def rows(d8, d13, d17, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (51.693, 0.446, 1.80518),  # 1
        (-51.693, 0.038, None),
        (6.644, 0.233, 1.7725),
        (1.987, 1.165, None),
        (-57.959, 0.233, 1.7725),  # 5
        (3.352, 0.058, None),
        (2.79, 0.543, 1.80518),
        (6.158, d8, None),
        (94.944, 0.135, 1.7495),
        (2.98, 0.543, 1.58913),  # 10
        (-4.381, 0.029, None),
        (2.798, 0.485, 1.51633),
        (-18.658, d13, None),
        (INF, 0.388, None),
        (-3.775, 0.349, 1.64769),  # 15
        (-1.789, 0.135, 1.6968),
        (6.016, d17, None),
        (-42.762, 0.349, 1.6968),
        (-3.736, 0.029, None),
        (4.642, 0.776, 1.58913),  # 20
        (-1.585, 0.194, 1.80518),
        (-3.185, 0.776, None),
        (INF, 1.165, 1.51633),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5132848A/example-1")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
