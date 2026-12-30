"""Zoom projection lens, 14 elements, focal length 1 to 1.37. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d13, d17, d24, d28
    1: (0.88194, 1.39141, 0.02476, 0.00758, -0.01131043),
    2: (0.57099, 1.10089, 0.49819, 0.1356, -0.01684613),
    3: (0.42236, 0.89813, 0.84488, 0.14037, -0.02140289),
}


def rows(d8, d13, d17, d24, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (2.5051, 0.34662, 1.77621),  # 1
        (7.0074, 0.00505, None),
        (2.2603, 0.09095, 1.48915),
        (1.1202, 0.3418, None),
        (4.1587, 0.07327, 1.48915),  # 5
        (1.1694, 0.40987, None),
        (-2.1776, 0.07579, 1.48915),
        (2.1776, d8, None),
        (-3.8907, 0.07074, 1.79173),
        (2.2032, 0.32969, 1.80811),  # 10
        (-2.2032, 0.17003, None),
        (2.0884, 0.1675, 1.81184),
        (30.8041, d13, None),
        (13.9745, 0.26325, 1.51825),
        (-1.5714, 0.00341, None),  # 15
        (-1.4812, 0.04042, 1.81264),
        (-2.0803, d17, None),
        (1.6201, 0.04548, 1.48915),
        (1.0396, 0.21964, None),
        (-0.7644, 0.04926, 1.65222),  # 20
        (1.9706, 0.31479, 1.49846),
        (-1.0, 0.05129, None),
        (3.8879, 0.18518, 1.74795),
        (-3.8879, d24, None),
        (4.0096, 0.21575, 1.65425),  # 25
        (-3.0177, 0.45736, None),
        (INF, 1.19498, 1.51825),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7773309B2/example-3")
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
