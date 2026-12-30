"""Zoom lens, 15 elements, 81.01 to 194.46 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d26
    1: (3.923, 37.211, 12.0, 44.83121),
    2: (26.143, 22.925, 4.065, 44.83193),
    3: (40.223, 1.196, 11.714, 44.83086),
}


def rows(d5, d10, d13, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (302.521, 3.0, 1.80518),  # 1
        (99.734, 6.034, 1.58913),
        (-276.288, 0.1, None),
        (87.859, 4.89, 1.58913),
        (1521.034, d5, None),  # 5
        (-249.143, 1.6, 1.713),
        (58.335, 2.97, None),
        (-75.382, 1.6, 1.713),
        (40.008, 4.19, 1.80518),
        (370.374, d10, None),  # 10
        (104.198, 1.6, 1.64769),
        (36.579, 6.44, 1.58913),
        (-129.164, d13, None),
        (36.673, 6.94, 1.51633),
        (188.364, 0.6, None),  # 15
        (54.993, 1.46, 1.64769),
        (31.252, 3.85, 1.54739),
        (144.658, 8.71, None),
        (-158.414, 2.39, 1.8061),
        (114.916, 33.17, None),  # 20
        (388.587, 2.42, 1.60729),
        (-95.805, 4.48, None),
        (-24.88, 1.32, 1.6228),
        (-60.604, 0.3, None),
        (49.996, 2.95, 1.54739),  # 25
        (126.851, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4094586A/example-3")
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
out["f_a"] = focal_length(build(table[13:20]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
