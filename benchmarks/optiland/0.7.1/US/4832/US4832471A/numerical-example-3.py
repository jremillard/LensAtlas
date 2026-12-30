"""Zoom lens, 15 elements, 1 to 9.19 mm, f/1.45 to 1.75. Optiland 0.7.1.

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
    1: (0.1807, 4.1231, 0.4049, 0.7085033),
    2: (3.1928, 0.6097, 0.9063, 0.7091408),
    3: (3.9545, 0.463, 0.2912, 0.7103014),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (12.993, 0.313, 1.80518),  # 1
        (5.223, 1.084, 1.62299),
        (-19.681, 0.018, None),
        (4.623, 0.602, 1.6228),
        (14.249, d5, None),  # 5
        (19.182, 0.144, 1.834),
        (1.643, 0.506, None),
        (-1.976, 0.12, 1.713),
        (2.047, 0.421, 1.84666),
        (-9.653, d10, None),  # 10
        (-2.835, 0.12, 1.6968),
        (-16.268, d12, None),
        (15.633, 0.469, 1.713),
        (-3.071, 0.156, None),
        (INF, 0.241, None),  # 15
        (4.4, 0.385, 1.62299),
        (-13.914, 0.222, None),
        (-2.994, 0.144, 1.84666),
        (-9.877, 0.018, None),
        (2.784, 0.481, 1.62299),  # 20
        (-140.998, 1.264, None),
        (2.793, 0.12, 1.80518),
        (1.42, 0.225, None),
        (-40.349, 0.301, 1.51633),
        (-4.754, 0.018, None),  # 25
        (2.198, 0.433, 1.63854),
        (INF, 0.602, None),
        (INF, 0.722, 1.51633),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4832471A/numerical-example-3")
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
