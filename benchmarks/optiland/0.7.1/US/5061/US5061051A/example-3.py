"""Zoom lens, 16 elements, 11.33 to 86.37 mm, f/1.25 to 2.01. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d13, d31
    1: (0.8, 31.7996, 3.1004, 8.25737),
    2: (21.1648, 8.5967, 5.9385, 8.187109),
    3: (32.62, 2.5075, 0.5725, 8.155037),
}


def rows(d5, d10, d13, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (165.674, 1.5, 1.84666),  # 1
        (48.86, 8.75, 1.713),
        (-151.311, 0.2, None),
        (38.828, 4.35, 1.713),
        (82.199, d5, None),  # 5
        (43.485, 0.7, 1.7725),
        (14.546, 5.4, None),
        (-18.923, 0.65, 1.6968),
        (18.923, 3.0, 1.84666),
        (-2509.856, d10, None),  # 10
        (-22.894, 0.75, 1.7725),
        (149.356, 1.75, 1.84666),
        (-149.356, d13, None),
        (-150.0, 3.0, 1.58913),
        (-38.988, 0.2, None),  # 15
        (2553.39, 5.55, 1.6968),
        (-29.439, 2.9, None),
        (38.471, 5.4, 1.6968),
        (-98.922, 2.3, None),
        (-33.126, 1.0, 1.84666),  # 20
        (311.144, 0.2, None),
        (24.513, 4.3, 1.48749),
        (74.317, 12.56, None),
        (54.705, 3.5, 1.48749),
        (-54.705, 0.2, None),  # 25
        (26.949, 0.8, 1.834),
        (11.749, 2.54, None),
        (14.263, 6.4, 1.51633),
        (-74.465, 5.0, None),
        (INF, 5.1, 1.51633),  # 30
        (INF, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5061051A/example-3")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
out["f_g1"] = focal_length(build(table[0:5]))
out["f_g2"] = focal_length(build(table[5:10]))
out["f_g3"] = focal_length(build(table[10:13]))
out["f_g4"] = focal_length(build(table[13:17]))
out["f_g5"] = focal_length(build(table[17:29]))
out["f_g51"] = focal_length(build(table[17:23]))
out["f_g52"] = focal_length(build(table[23:29]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
