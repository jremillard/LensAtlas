"""Zoom lens, 13 elements, 1 to 5.52 mm, f/1.25 to 1.75. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d11, d13, d27
    1: (0.108, 2.625, 0.168, 1.128, 0.7738962),
    2: (1.722, 1.011, 1.077, 0.219, 0.7747826),
    3: (2.36, 0.373, 0.168, 1.128, 0.7794644),
}


def rows(d5, d10, d11, d13, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (9.49, 0.17, 1.80518),  # 1
        (3.589, 0.691, 1.62299),
        (-24.626, 0.016, None),
        (3.999, 0.425, 1.6968),
        (32.462, d5, None),  # 5
        (-11.112, 0.302, 1.84666),
        (-1.92, 0.106, 1.60311),
        (1.616, 0.236, None),
        (-1.678, 0.106, 1.7725),
        (28.879, d10, None),  # 10
        (INF, d11, None),
        (6.278, 0.425, 1.51633),
        (-3.678, d13, None),
        (5.954, 0.319, 1.744),
        (-42.698, 0.221, None),  # 15
        (-2.175, 0.106, 1.84666),
        (-4.689, 0.016, None),
        (2.145, 0.414, 1.6968),
        (23.27, 0.79, None),
        (4.876, 0.117, 1.80518),  # 20
        (1.345, 0.237, None),
        (-130.44, 0.266, 1.51633),
        (-2.624, 0.016, None),
        (1.591, 0.446, 1.72),
        (-15.083, 0.212, None),  # 25
        (INF, 0.585, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4854681A/example-3")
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
out["f_g1"] = focal_length(build(table[0:5]))
out["f_g2"] = focal_length(build(table[5:10]))
out["f_g3"] = focal_length(build(table[11:13]))
out["f_g4"] = focal_length(build(table[13:27]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
