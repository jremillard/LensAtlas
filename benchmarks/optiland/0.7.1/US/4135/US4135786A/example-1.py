"""Zoom lens, 17 elements, 5.7 to 70 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 21  # not given in the patent
EPD = 0.29  # no value depends on it

POSITIONS = {  # d8, d13, d15, d20, d32
    1: (0.4917, 26.434, 37.8258, 1.8722, 8.295085),
    2: (24.8117, 11.234, 14.9183, 15.6597, 8.294826),
    3: (32.3317, 9.034, 0.857, 24.4009, 8.288984),
}


def rows(d8, d13, d15, d20, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (-378.222, 2.0, 1.80518),  # 1
        (92.0, 0.85, None),
        (111.49, 8.32, 1.60311),
        (-183.481, 0.15, None),
        (84.501, 7.02, 1.60311),  # 5
        (-585.935, 0.15, None),
        (52.4202, 6.12, 1.6968),
        (171.871, d8, None),
        (81.7551, 1.0, 1.804),
        (17.009, 6.43, None),  # 10
        (-30.4226, 0.68, 1.804),
        (19.722, 6.17, 1.92286),
        (300.52, d13, None),
        (-22.044, 3.03, 1.60311),
        (-29.1956, d15, None),  # 15
        (-239.781, 4.6, 1.6968),
        (-36.475, 0.15, None),
        (44.6965, 7.23, 1.6516),
        (-29.7397, 0.8, 1.80518),
        (-101.31, d20, None),  # 20
        (-27.6207, 0.8, 1.60311),
        (172.266, 1.5, None),
        (INF, 11.0, 1.63854),
        (INF, 5.5, None),
        (47.7667, 2.85, 1.8061),  # 25
        (-51.5094, 0.15, None),
        (11.4457, 4.12, 1.6516),
        (72.7306, 1.58, None),
        (154.928, 0.7, 1.80518),
        (8.1, 7.85, None),  # 30
        (15.51, 2.0, 1.60311),
        (-173.896, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4135786A/example-1")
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
