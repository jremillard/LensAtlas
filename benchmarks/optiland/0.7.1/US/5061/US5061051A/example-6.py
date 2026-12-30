"""Zoom lens, 17 elements, 11.32 to 86.46 mm, f/1.25 to 2.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.57  # no value depends on it

POSITIONS = {  # d5, d10, d13, d32
    1: (0.8, 32.2426, 2.8574, 7.716136),
    2: (21.1517, 8.8655, 5.8828, 7.67603),
    3: (32.5996, 2.7628, 0.5376, 7.605588),
}


def rows(d5, d10, d13, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (158.371, 1.5, 1.84666),  # 1
        (48.75, 8.3, 1.713),
        (-200.136, 0.2, None),
        (41.497, 4.7, 1.713),
        (111.745, d5, None),  # 5
        (49.466, 0.7, 1.7725),
        (14.825, 5.5, None),
        (-19.621, 0.65, 1.6968),
        (19.63, 3.0, 1.84666),
        (40027.23, d10, None),  # 10
        (-24.197, 0.75, 1.6968),
        (84.04, 1.8, 1.84666),
        (-1052.816, d13, None),
        (-998.172, 2.8, 1.62299),
        (-54.206, 0.2, None),  # 15
        (483.696, 5.6, 1.6968),
        (-30.697, 3.1, None),
        (38.513, 6.9, 1.65844),
        (-38.5, 1.0, 1.80518),
        (-88.465, 2.1, None),  # 20
        (-31.712, 1.0, 1.84666),
        (-204.4, 0.2, None),
        (22.205, 4.0, 1.58913),
        (43.58, 10.95, None),
        (61.36, 3.0, 1.48749),  # 25
        (-61.367, 0.2, None),
        (34.317, 0.8, 1.834),
        (11.677, 2.45, None),
        (14.984, 6.3, 1.62299),
        (-80.369, 5.0, None),  # 30
        (INF, 5.9, 1.51633),
        (INF, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5061051A/example-6")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_g2"] = focal_length(build(table[5:10]))
out["f_g3"] = focal_length(build(table[10:13]))
out["f_g4"] = focal_length(build(table[13:17]))
out["f_g5"] = focal_length(build(table[17:30]))
out["f_g51"] = focal_length(build(table[17:24]))
out["f_g52"] = focal_length(build(table[24:30]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
