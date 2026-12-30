"""Zoom lens, 16 elements, 11.33 to 86.4 mm, f/1.25 to 2. Optiland 0.7.1.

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
    1: (0.8, 31.6999, 3.1996, 8.259131),
    2: (21.1648, 8.4961, 6.039, 8.188639),
    3: (32.62, 2.5197, 0.5603, 8.156859),
}


def rows(d5, d10, d13, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (168.122, 1.5, 1.84666),  # 1
        (49.045, 8.75, 1.713),
        (-152.545, 0.2, None),
        (38.677, 4.35, 1.713),
        (82.62, d5, None),  # 5
        (43.789, 0.7, 1.7725),
        (14.511, 5.4, None),
        (-18.95, 0.65, 1.6968),
        (18.95, 3.0, 1.84666),
        (-1221.811, d10, None),  # 10
        (-22.705, 0.75, 1.713),
        (139.081, 1.75, 1.80518),
        (-230.657, d13, None),
        (-150.0, 3.35, 1.58913),
        (-35.448, 0.2, None),  # 15
        (-654.012, 5.2, 1.6968),
        (-29.615, 2.9, None),
        (33.834, 5.8, 1.6968),
        (-95.149, 2.0, None),
        (-35.859, 1.0, 1.84666),  # 20
        (155.152, 0.2, None),
        (22.564, 3.7, 1.48749),
        (40.653, 13.04, None),
        (90.001, 3.4, 1.48749),
        (-40.839, 0.2, None),  # 25
        (33.522, 0.8, 1.801),
        (12.155, 2.66, None),
        (15.348, 6.4, 1.62299),
        (-98.075, 5.0, None),
        (INF, 5.1, 1.51633),  # 30
        (INF, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5061051A/example-5")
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
