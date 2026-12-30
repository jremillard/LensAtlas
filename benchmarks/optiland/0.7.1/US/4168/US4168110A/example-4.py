"""Zoom lens, 11 elements, 100 to 195 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d22
    1: (64.94, 84.427644),
    2: (20.73, 113.581866),
    3: (0.33, 139.812474),
}


def rows(d6, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (241.483, 3.61, 1.834),  # 1
        (56.89, 10.71, None),
        (-3723.676, 2.93, 1.804),
        (227.643, 4.53, None),
        (84.819, 6.44, 1.80518),  # 5
        (364.197, d6, None),
        (67.367, 5.37, 1.64),
        (263.198, 0.12, None),
        (54.131, 4.88, 1.72916),
        (120.235, 0.12, None),  # 10
        (44.348, 4.39, 1.51821),
        (75.268, 6.53, None),
        (226.418, 8.99, 1.80518),
        (30.668, 13.39, None),
        (67.029, 12.12, 1.6223),  # 15
        (-126.95, 0.39, None),
        (91.585, 4.88, 1.5927),
        (-55.528, 1.45, None),
        (-50.958, 1.95, 1.804),
        (49.208, 0.78, None),  # 20
        (48.151, 3.51, 1.6968),
        (85.963, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4168110A/example-4")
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
