"""Zoom lens, 20 elements, 7.239 to 68.83 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 22
EPD = 0.36  # no value depends on it

POSITIONS = {  # d6, d11, d17, d36
    1: (1.179, 68.564, 2.121, 9.306885),
    2: (15.005, 47.551, 9.308, 9.306837),
    3: (28.831, 12.458, 30.575, 9.306786),
}


def rows(d6, d11, d17, d36):
    """Surfaces 1 to 36: radius, thickness, index."""
    return [
        (168.29, 1.7, 1.80518),  # 1
        (54.169, 0.78, None),
        (55.638, 9.0, 1.64),
        (-169.83, 0.2, None),
        (43.387, 6.0, 1.64),  # 5
        (164.541, d6, None),
        (414.98, 1.0, 1.713),
        (18.635, 5.2, None),
        (-31.727, 0.7, 1.6968),
        (19.199, 3.5, 1.80518),  # 10
        (102.561, d11, None),
        (200.58, 1.5, 1.80518),
        (42.381, 0.99, None),
        (46.967, 6.5, 1.64),
        (-38.752, 0.2, None),  # 15
        (36.555, 3.0, 1.6516),
        (108.907, d17, None),
        (-73.881, 0.7, 1.6516),
        (22.26, 2.3, 1.80518),
        (44.8785, 2.35, None),  # 20
        (INF, 11.0, 1.63854),
        (INF, 6.0, None),
        (21.144, 2.45, 1.762),
        (71.845, 1.4, None),
        (11.782, 3.62, 1.713),  # 25
        (32.121, 1.42, 1.80518),
        (8.3216, 6.18, None),
        (-13.972, 1.0, 1.7847),
        (53.881, 4.66, 1.6779),
        (-18.843, 0.5, None),  # 30
        (133.88, 1.84, 1.66446),
        (-31.226, 0.1, None),
        (22.425, 1.89, 1.589),
        (315.807, 1.2, None),
        (INF, 6.8, 1.63854),  # 35
        (INF, d36, None),  # 36
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US3972591A/example-3")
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
out["f_a"] = focal_length(build(table[0:6]))
out["f_b"] = focal_length(build(table[6:11]))
out["f_c"] = focal_length(build(table[11:17]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
