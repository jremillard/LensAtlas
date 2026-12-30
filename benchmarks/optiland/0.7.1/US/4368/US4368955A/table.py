"""Zoom lens, 26 elements, 18 to 270 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 26  # not given in the patent
EPD = 0.95  # no value depends on it

POSITIONS = {  # d13, d20, d25, d47
    1: (0.288, 114.323, 30.0, 24.96569),
    2: (61.951, 47.646, 35.014, 24.91472),
    3: (96.069, 18.8, 29.742, 24.92852),
    4: (113.52, 24.541, 6.55, 25.18332),
}


def rows(d13, d20, d25, d47):
    """Surfaces 1 to 47: radius, thickness, index."""
    return [
        (122.41, 2.49, 1.689),  # 1
        (93.16, 25.0, None),
        (-137.53, 2.088, 1.689),
        (395.18, 0.5, None),
        (163.7, 7.0, 1.8),  # 5
        (247.13, 26.0, None),
        (488.6, 1.945, 1.8051),
        (158.05, 25.0, 1.48725),
        (-139.46, 0.156, None),
        (282.29, 18.0, 1.6405),  # 10
        (-362.36, 0.078, None),
        (140.62, 11.0, 1.6405),
        (560.32, d13, None),
        (94.63, 2.0, 1.8),
        (54.52, 11.0, None),  # 15
        (-435.05, 2.0, 1.8),
        (283.88, 4.0, None),
        (-127.56, 2.0, 1.713),
        (44.22, 10.0, 1.788),
        (143.8, d20, None),  # 20
        (-77.95, 2.0, 1.744),
        (270.34, 7.0, None),
        (-61.02, 2.0, 1.744),
        (76.42, 12.0, 1.788),
        (-81.91, d25, None),  # 25
        (257.07, 15.0, 1.689),
        (-100.76, 0.5, None),
        (291.24, 7.0, 1.689),
        (-4276.76, 0.5, None),
        (138.27, 16.0, 1.623),  # 30
        (-83.36, 2.32, 1.7315),
        (430.87, 14.0, None),
        (-98.95, 10.0, 1.6204),
        (-64.86, 2.0, 1.7315),
        (-956.8, 0.2, None),  # 35
        (97.47, 10.0, 1.6204),
        (-1670.3, 60.0, None),
        (-100.92, 6.0, 1.699),
        (-64.28, 5.0, None),
        (-80.25, 2.32, 1.696),  # 40
        (51.18, 5.8, None),
        (80.82, 10.0, 1.6204),
        (-89.41, 0.232, None),
        (78.15, 4.64, 1.62),
        (5667.83, 1.16, None),  # 45
        (INF, 65.2, 1.5168),
        (INF, d47, None),  # 47
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4368955A/table")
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
out["f_g1"] = focal_length(build(table[0:13]))
out["f_g2"] = focal_length(build(table[13:20]))
out["f_g3"] = focal_length(build(table[20:25]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
