"""Zoom lens, 18 elements, 90 to 175 mm, f/4.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d15, d18, d30
    1: (1.0, 23.31, 15.1, 40.57514),
    2: (7.52, 21.15, 10.74, 40.47818),
    3: (19.63, 15.08, 4.7, 40.3795),
    4: (23.05, 12.45, 3.9, 40.62791),
    5: (26.24, 9.77, 3.39, 40.67708),
    6: (29.05, 7.02, 3.3, 40.73921),
    7: (31.55, 4.21, 3.6, 40.79523),
    8: (33.78, 1.34, 4.22, 40.8666),
}


def rows(d10, d15, d18, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (224.298, 3.5, 1.805),  # 1
        (108.89, 7.8, 1.643),
        (-307.317, 0.3, None),
        (67.511, 3.5, 1.805),
        (50.481, 10.1, 1.487),  # 5
        (1962.678, 2.4, None),
        (-151.829, 3.0, 1.773),
        (274.046, 1.758, None),
        (-515.802, 4.0, 1.757),
        (-111.178, d10, None),  # 10
        (-128.76, 2.0, 1.569),
        (46.925, 3.5, None),
        (-66.815, 2.0, 1.623),
        (35.262, 6.223, 1.728),
        (1462.528, d15, None),  # 15
        (380.58, 4.11, 1.487),
        (-35.6976, 2.0, 1.805),
        (-56.161, d18, None),
        (62.904, 3.392, 1.487),
        (345.723, 0.1, None),  # 20
        (29.223, 6.915, 1.487),
        (1139.097, 1.972, 1.689),
        (81.429, 25.546, None),
        (103.463, 3.58, 1.805),
        (-1071.644, 7.757, None),  # 25
        (-22.798, 2.08, 1.834),
        (43.784, 7.155, 1.487),
        (-49.4, 0.1, None),
        (57.055, 4.84, 1.805),
        (251.679, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4145115A/table-i")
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
out["f_a"] = focal_length(build(table[0:3]))
out["f_b"] = focal_length(build(table[3:6]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
table = rows(*POSITIONS[7])
lens = build(table)
out["f_7"] = focal_length(lens)
table = rows(*POSITIONS[8])
lens = build(table)
out["f_8"] = focal_length(lens)
print(json.dumps(out))
