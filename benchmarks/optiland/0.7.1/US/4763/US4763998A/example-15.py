"""Zoom lens, 14 elements, 1 to 5.52 mm, f/1.25 to 1.78. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d11, d16, d28
    1: (0.2701, 2.0893, 1.6853, 0.3828, 0.342572),
    2: (1.6098, 0.7496, 1.0109, 1.0572, 0.342555),
    3: (2.1797, 0.1797, 0.3438, 1.7242, 0.342629),
}


def rows(d5, d10, d11, d16, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (16.5397, 0.2201, 1.80518),  # 1
        (4.6294, 0.7847, 1.51633),
        (-8.3162, 0.0144, None),
        (3.1504, 0.3923, 1.63854),
        (10.0607, d5, None),  # 5
        (-12.4582, 0.1148, 1.7859),
        (1.6793, 0.3636, None),
        (-2.3591, 0.1053, 1.60311),
        (1.9954, 0.3445, 1.84666),
        (33.9903, d10, None),  # 10
        (INF, d11, None),
        (13.9294, 0.3923, 1.65844),
        (-2.8614, 0.0144, None),
        (3.4504, 0.5742, 1.65844),
        (-2.4751, 0.1244, 1.84666),  # 15
        (-15.4552, d16, None),
        (-1.9267, 0.1148, 1.51633),
        (17.7685, 0.7273, None),
        (10.5337, 0.4402, 1.65844),
        (-2.6152, 0.2947, None),  # 20
        (8.5295, 0.1148, 1.84666),
        (1.763, 0.3254, None),
        (26.8853, 0.3254, 1.62299),
        (-2.9308, 0.0144, None),
        (1.9921, 0.5167, 1.62299),  # 25
        (-338.6609, 0.4785, None),
        (INF, 0.5263, 1.51633),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4763998A/example-15")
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
