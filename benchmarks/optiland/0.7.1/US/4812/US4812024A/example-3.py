"""Zoom lens, 14 elements, 1 to 5.6 mm, f/1.4 to 1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (0.1256, 2.2294, 0.2141, 0.785931),
    2: (2.154, 0.2614, 0.1537, 0.787948),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (7.793, 0.134, 1.80518),  # 1
        (3.503, 0.569, 1.51633),
        (-10.463, 0.016, None),
        (2.804, 0.397, 1.60311),
        (12.784, d5, None),  # 5
        (10.092, 0.086, 1.713),
        (1.247, 0.299, None),
        (-1.632, 0.086, 1.713),
        (1.72, 0.268, 1.80518),
        (-204.843, d10, None),  # 10
        (-2.609, 0.096, 1.713),
        (-33.052, d12, None),
        (22.168, 0.387, 1.713),
        (-2.037, 0.107, None),
        (INF, 0.215, None),  # 15
        (4.745, 0.268, 1.65844),
        (-8.724, 0.19, None),
        (-2.084, 0.107, 1.80518),
        (-5.021, 0.016, None),
        (3.134, 0.268, 1.63854),  # 20
        (-48.809, 1.397, None),
        (5.383, 0.086, 1.80518),
        (1.798, 0.115, None),
        (4.523, 0.311, 1.51633),
        (-2.536, 0.016, None),  # 25
        (2.917, 0.279, 1.51633),
        (-6.661, 0.43, None),
        (INF, 0.591, 1.51633),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4812024A/example-3")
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
