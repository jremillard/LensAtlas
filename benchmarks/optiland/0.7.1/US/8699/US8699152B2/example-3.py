"""Projection zoom lens, 16 elements, 1 to 1.86 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.05  # no value depends on it

POSITIONS = {  # d11, d14, d16, d19, d28, d32
    1: (1.075, 2.011, 0.17, 0.767, 0.531, -0.001729176),
    2: (0.537, 1.21, 1.162, 0.229, 1.416, -0.003561675),
    3: (0.429, 0.042, 1.437, 0.306, 2.34, -0.004376982),
}


def rows(d11, d14, d16, d19, d28, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (3.18, 0.128, 1.8052),  # 1
        (1.921, 0.271, None),
        (2.878, 0.415, 1.7725),
        (15.371, 0.009, None),
        (3.075, 0.094, 1.7725),  # 5
        (1.305, 0.394, None),
        (9.257, 0.086, 1.7725),
        (1.926, 0.33, None),
        (-4.025, 0.077, 1.618),
        (1.561, 0.305, 1.7725),  # 10
        (6.038, d11, None),
        (4.337, 0.086, 1.8052),
        (1.355, 0.541, 1.8),
        (-5.408, d14, None),
        (3.292, 0.191, 1.713),  # 15
        (-23.235, d16, None),
        (INF, 0.086, None),
        (-3.288, 0.151, 1.5174),
        (28.323, d19, None),
        (2.938, 0.06, 1.8052),  # 20
        (1.868, 0.091, None),
        (20.159, 0.202, 1.497),
        (-1.621, 0.078, None),
        (-1.107, 0.06, 1.788),
        (3.168, 0.336, 1.497),  # 25
        (-1.668, 0.009, None),
        (7.002, 0.404, 1.497),
        (-1.538, d28, None),
        (8.531, 0.238, 1.5891),
        (-4.802, 0.257, None),  # 30
        (INF, 2.993, 1.5163),
        (INF, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8699152B2/example-3")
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
